#!/usr/bin/env python3
"""Shared runtime used by the self-contained John H. Doolittle Python ports.

Each released game includes its own copy of this module so it can be moved or
unzipped independently.  The runtime intentionally implements only the common
mechanics seen in the supplied Turbo BASIC adventures: a fixed room map, a
five-item inventory, fifteen object slots per room, a two-word parser, a
300-turn session limit, and local JSON save/restore.  Game-specific puzzles and
text remain in the game's main Python module rather than being hidden here.

The original classroom/session reporting systems are intentionally absent.
"""
from __future__ import annotations

import json
from etc_runtime import read_save, save_path, write_save
from pathlib import Path
from typing import Any, Optional

DIRECTION_NAMES = ("NORTH", "SOUTH", "EAST", "WEST", "UP", "DOWN")
DIRECTION_INDEX = {
    "NORTH": 0, "N": 0,
    "SOUTH": 1, "S": 1,
    "EAST": 2, "E": 2,
    "WEST": 3, "W": 3,
    "UP": 4, "U": 4,
    "DOWN": 5, "D": 5,
}


class AdventureBase:
    """Reusable mechanics for the converted text adventures.

    Subclasses supply static world data and implement ``evaluate()`` plus any
    automatic room-entry events.  Lists retain the BASIC convention that room
    number 1 is the first real room; element 0 is an unused sentinel.
    """

    program_title = "Adventure"
    version = "0.0.0"
    save_filename = "adventure_save.json"
    room_names: list[str] = [""]
    room_text: list[tuple[str, str]] = [("", "")]
    movement: list[list[int]] = [[0, 0, 0, 0, 0, 0]]
    object_aliases: dict[str, str] = {}
    initial_objects: dict[int, list[str]] = {}
    start_room = 1
    inventory_size = 5
    room_object_slots = 15
    max_turns = 300

    def __init__(self) -> None:
        self.room = self.start_room
        self.turn_number = 0
        self.game_state = 0  # 0 running, 1 won, -1 lost, 2 quit/time limit
        self.flags = [0] * max(40, len(self.room_names) + 5)
        self.inventory = ["EMPTY"] * self.inventory_size
        self.room_objects = [
            ["EMPTY"] * self.room_object_slots for _ in range(len(self.room_names))
        ]
        for room, objects in self.initial_objects.items():
            for slot, value in enumerate(objects[: self.room_object_slots]):
                self.room_objects[room][slot] = value
        # Most Doolittle games simply print the room name.  Games with long
        # descriptions may initialize this differently in reset_game_state().
        self.described = [True] * len(self.room_names)
        self.extra: dict[str, Any] = {}
        self.reset_game_state()

    @property
    def save_file(self) -> Path:
        """Return the game-specific per-user save path."""
        return save_path(self.save_filename)

    def reset_game_state(self) -> None:
        """Hook for game-specific counters, starting inventory, and flags."""

    # ---------------------------- Main loop ----------------------------
    def run(self) -> None:
        """Run until the game is won, lost, quit, or reaches the turn limit."""
        while self.game_state == 0:
            self.turn_number += 1
            if self.turn_number == 295:
                print("Type SAVE GAME and then QUIT if you want to preserve this position.")
            if self.turn_number >= self.max_turns:
                self.game_state = 2
                break
            if self.turn_number == 1:
                self.game_starter()
            skip_command = self.describe()
            if self.game_state != 0:
                break
            if skip_command:
                continue
            try:
                verb, obj = self.read_command()
            except EOFError:
                # Redirected input ending before the adventure is complete is a
                # normal shell condition, so terminate cleanly rather than
                # showing a Python traceback.
                print("\nEnd of input before the adventure was completed.")
                self.game_state = 2
                break
            self.evaluate(verb, obj)
        self.closing()

    def game_starter(self) -> None:
        """Print the game-specific introduction; subclasses override."""

    def describe(self) -> bool:
        """Display location, exits, visible objects, inventory, then events.

        Return ``True`` when an automatic event consumes the turn, mirroring
        the BASIC programs' FLAG(14)/EXIT SUB pattern.
        """
        if self.room_text and self.room < len(self.room_text):
            line1, line2 = self.room_text[self.room]
        else:
            line1 = line2 = ""
        if not self.described[self.room] and (line1 or line2):
            if line1:
                print(line1)
            if line2:
                print(line2)
            self.described[self.room] = True
        else:
            print(f"You are in the  {self.room_names[self.room]}")

        exits = [
            DIRECTION_NAMES[i]
            for i, destination in enumerate(self.movement[self.room])
            if destination != 0
        ]
        print("The noticeable exits are: " + (" ".join(exits) if exits else "none"))
        objects = [x for x in self.room_objects[self.room] if not x.startswith("EMPTY")]
        print("The noticeable objects are: " + ("   ".join(objects) if objects else "noticeably absent!"))
        carried = [x for x in self.inventory if x != "EMPTY"]
        print("You are carrying: " + ("   ".join(carried) if carried else "nothing at all."))
        return self.describe_events()

    def describe_events(self) -> bool:
        """Game-specific automatic events after room description."""
        return False

    def closing(self) -> None:
        """Game-specific ending text; subclasses normally override."""
        if self.game_state == 1:
            print("You won the game.")
        elif self.game_state == 2:
            print("This game is over.")

    # ----------------------------- Parser ------------------------------
    def read_command(self) -> tuple[str, str]:
        """Read one command using the original one/two-word grammar."""
        while True:
            raw = input("\n*****************************************************************\nCOMMAND: ").strip()
            if not raw:
                continue
            parts = raw.upper().split()
            if len(parts) > 2:
                print("Two words only, please.")
                continue
            verb = parts[0]
            obj = parts[1] if len(parts) == 2 else ""
            return verb, self.object_aliases.get(obj, obj)

    # ----------------------- State/helper methods ----------------------
    def present_index(self, obj: str, room: Optional[int] = None) -> Optional[int]:
        """Return an object's zero-based room slot, or ``None``."""
        room = self.room if room is None else room
        try:
            return self.room_objects[room].index(obj)
        except ValueError:
            return None

    def carry_index(self, obj: str) -> Optional[int]:
        """Return an inventory slot, or ``None`` if the object is not carried."""
        try:
            return self.inventory.index(obj)
        except ValueError:
            return None

    def first_empty_inventory(self) -> Optional[int]:
        try:
            return self.inventory.index("EMPTY")
        except ValueError:
            return None

    def first_empty_room_slot(self, room: Optional[int] = None) -> Optional[int]:
        room = self.room if room is None else room
        try:
            return self.room_objects[room].index("EMPTY")
        except ValueError:
            return None

    def set_object(self, room: int, slot: int, value: str) -> None:
        self.room_objects[room][slot] = value

    def move(self, verb: str, obj: str) -> Optional[int]:
        """Resolve a movement command and return its direction index."""
        word = verb if len(verb) == 1 else obj
        d = DIRECTION_INDEX.get(word)
        if d is None:
            print("You can't go that way")
            return None
        destination = self.movement[self.room][d]
        if destination == 0:
            print("You can't go that way")
        else:
            self.room = destination
        return d

    def standard_get(self, obj: str, *, got_text: str = "GOT IT") -> bool:
        """Apply the common GET/TAKE behavior.  Return True on success."""
        idx = self.present_index(obj)
        if idx is None:
            print(f"I don't see  {obj}")
            return False
        if obj.endswith("*"):
            print("I can't handle it")
            return False
        inv = self.first_empty_inventory()
        if inv is None:
            print("You're carrying too much.  DROP something.")
            return False
        self.inventory[inv] = obj
        self.room_objects[self.room][idx] = "EMPTY"
        print(got_text)
        return True

    def standard_drop(self, obj: str, *, ok_text: str = "OK") -> bool:
        """Apply the common DROP/PUT/GIVE behavior.  Return True on success."""
        idx = self.carry_index(obj)
        if idx is None:
            print(f"You don't have the {obj}")
            return False
        slot = self.first_empty_room_slot()
        if slot is None:
            print("This room is full, take it elsewhere")
            return False
        self.room_objects[self.room][slot] = obj
        self.inventory[idx] = "EMPTY"
        print(ok_text)
        return True

    # -------------------------- Save/restore ---------------------------
    def save_payload_extra(self) -> dict[str, Any]:
        """Return game-specific state that must survive SAVE GAME."""
        return dict(self.extra)

    def restore_payload_extra(self, payload: dict[str, Any]) -> None:
        self.extra = dict(payload)

    def save_game(self) -> None:
        """Save gameplay state to readable JSON; reporting data is excluded."""
        payload = {
            "format": 1,
            "program": self.program_title,
            "version": self.version,
            "room": self.room,
            "inventory": self.inventory,
            "room_objects": self.room_objects,
            "flags": self.flags,
            "described": self.described,
            "extra": self.save_payload_extra(),
        }
        write_save(self.save_file, payload)

    def restore_game(self) -> None:
        """Restore the JSON state while leaving the session turn count local."""
        payload = read_save(self.save_file, self, self.program_title, 1)
        if payload.get("program") != self.program_title:
            raise ValueError("save file belongs to a different game")
        self.room = int(payload["room"])
        self.inventory = list(payload["inventory"])
        self.room_objects = [list(row) for row in payload["room_objects"]]
        self.flags = [int(x) for x in payload["flags"]]
        self.described = [bool(x) for x in payload.get("described", self.described)]
        self.restore_payload_extra(dict(payload.get("extra", {})))

    def common_command(self, verb: str, obj: str) -> bool:
        """Handle commands whose behavior is common across the supplied games."""
        if verb in {"QUIT", "Q"}:
            self.game_state = 2
            return True
        if verb == "SAVE":
            if obj != "GAME":
                print("SAVE GAME")
            else:
                try:
                    self.save_game()
                    print(f"OK - saved to {self.save_file.name}")
                except OSError as exc:
                    print(f"Unable to save game: {exc}")
            return True
        if verb == "RESTORE" or (verb == "LOAD" and obj == "GAME" and getattr(self, "load_is_restore", False)):
            if obj != "GAME":
                print("RESTORE GAME")
            else:
                try:
                    self.restore_game()
                    print(f"OK - restored from {self.save_file.name}")
                except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
                    print(f"Unable to restore game: {exc}")
            return True
        if verb in {"INVENTORY", "I"}:
            carried = [x for x in self.inventory if x != "EMPTY"]
            print("   YOU CARRY: " + ("   ".join(carried) if carried else "NOTHING AT ALL"))
            return True
        return False

    def evaluate(self, verb: str, obj: str) -> None:
        """Execute one command.  Every game supplies its own implementation."""
        raise NotImplementedError
