#!/usr/bin/env python3
"""Cave of the Troll by John H Doolittle — Python 3 port.

Original program/source: John H. Doolittle.
Original Turbo BASIC program header: TROLL, dated 1990 and revised through 1996.
The supplied project description states that the source was released in 2023.

The adventure asks the player to explore an eight-room cave, find four coins
worth exactly 41 cents, and pay the troll at the entryway.  This conversion
preserves the room map, five-item inventory, two-word parser, object aliases,
BROOM/KEY puzzle, 300-turn session limit, and original-style player text.

The original LOGON, REPORT.DTA, TROLDATA.TXT, timing/statistics, name-number,
and command-history code has intentionally been removed from the active port.
The supplied reporting files/schema were incomplete and are not gameplay.

Python port version: 1.0.1 (2026).  Standard-library only.
"""
from __future__ import annotations

from adventure_engine import AdventureBase, DIRECTION_INDEX


# ---------------------------------------------------------------------------
# Internal maintenance notes
# ---------------------------------------------------------------------------
# The BASIC games use 1-based room numbers.  The Python tables deliberately
# retain that numbering by reserving element 0, which makes comparisons with
# the archived source straightforward.  Each movement row is ordered
# NORTH, SOUTH, EAST, WEST, UP, DOWN; 0 means there is no exit.
#
# Room objects retain the original 15-slot model and the five-item inventory.
# Names beginning with EMPTY are hidden placeholders, a trailing * identifies
# scenery/non-carryable objects, and a trailing ! identifies treasure in games
# that use treasure scoring.  ``object_aliases`` reproduces the BASIC OBJ$/
# OBJ2$ normalizations.
#
# ``describe_events`` contains automatic room/turn effects that BASIC handled
# after printing a room.  ``evaluate`` contains game-specific verbs and puzzle
# transitions.  Generic movement, GET/DROP, inventory, JSON save/restore, and
# the two-word parser live in adventure_engine.py.
#
# The active port intentionally has no LOGON, REPORT.DTA, per-session classroom
# data file, command-history capture, or performance-statistics subsystem.
# Flag meanings inherited from CAVE.BAS:
#   1 game state; 2 upper-hall key/door state; 3 broom/dust-closet state.
# ``extra["total_cents"]`` replaces BASIC TOTAL and is gameplay state.
PROGRAM_TITLE = "Cave of the Troll by John H Doolittle"
VERSION = "1.0.1"
SAVE_FILENAME = "cave_of_the_troll_by_john_h_doolittle_save.json"

ROOM_NAMES = [
    "", "ENTRYWAY", "BROOM CLOSET", "UPPER HALL", "VAULT",
    "DUST CLOSET", "LOWER HALL", "DEN", "GAMEROOM",
]

MOVEMENT = [
    [0, 0, 0, 0, 0, 0],
    [0, 3, 0, 0, 0, 0],
    [0, 0, 3, 0, 0, 0],
    [1, 0, 4, 2, 0, 6],
    [0, 0, 0, 3, 0, 0],
    [0, 0, 6, 0, 0, 0],
    [0, 8, 7, 5, 3, 0],
    [0, 0, 0, 6, 0, 0],
    [6, 0, 0, 0, 0, 0],
]

OBJECT_ALIASES = {
    "SIGN": "SIGN*", "PENNY": "PENNY!", "NICKEL": "NICKEL!",
    "NICKLE": "NICKEL!", "DIME": "DIME!", "QUARTER": "QUARTER!",
}

INITIAL_OBJECTS = {
    1: ["SIGN*"],
    2: ["BROOM"],
    3: ["LOCKED DOOR*"],
    4: ["PENNY!"],
    5: ["SIGN*", "EMPTYKEY"],
    6: ["QUARTER!"],
    7: ["NICKEL!"],
    8: ["DIME!"],
}


class CaveOfTheTrollGame(AdventureBase):
    """Faithful gameplay state and command evaluator for CAVE.BAS."""

    program_title = PROGRAM_TITLE
    version = VERSION
    save_filename = SAVE_FILENAME
    room_names = ROOM_NAMES
    movement = MOVEMENT
    object_aliases = OBJECT_ALIASES
    initial_objects = INITIAL_OBJECTS
    start_room = 1
    load_is_restore = True

    def reset_game_state(self) -> None:
        # TOTAL in CAVE.BAS records cents surrendered at the entryway.
        self.extra = {"total_cents": 0}

    @property
    def total_cents(self) -> int:
        return int(self.extra.get("total_cents", 0))

    @total_cents.setter
    def total_cents(self, value: int) -> None:
        self.extra["total_cents"] = int(value)

    def game_starter(self) -> None:
        """Print the original introduction and one-time ASCII map."""
        print("      Welcome to the Cave of the TROLL Adventure!\n")
        print("    Woe is you!  You were at a carnival and entered")
        print("the CAVE OF THE TROLL because the admission was free!")
        print("Little did you know that you would have to pay to get")
        print("out!  And you haven't a cent!!!\n")
        print("    Your task is to find some money, pay the troll the toll,")
        print("and return to your dull, but safe existence!  Luckily, you")
        print("can find some coins in the cave.  Trolls, having no pockets,")
        print("drop coins everywhere.  Find the 41 cents you'll need to get out.\n")
        print("Give commands as VERB then OBJECT, such as GO NORTH, READ SIGN,")
        print("GET QUARTER, DROP DIME, and USE BROOM.  N/S/E/W/U/D and Q work too.")
        print("Objects ending in * cannot be picked up.")
        input("If you're through taking notes, press the ENTER key to begin")
        print("\nHere is a map of THE CAVE: (You won't see it again)\n")
        print("                              ************")
        print("You start in the ENTRY WAY->  *  ENTRY   *")
        print("                              *   WAY    *")
        print("                              ************")
        print("                                   :")
        print("               ************   ************   ************")
        print("               *  BROOM   *<->*  UPPER   *<->*  VAULT   *")
        print("               * CLOSET   *   *   HALL   *   *          *")
        print("               ************  /************   ************")
        print("                            /")
        print("************   ************   ************")
        print("*  DUST    *<->*  LOWER   *<->*   DEN    *")
        print("* CLOSET   *   *   HALL   *   *          *")
        print("************   ************   ************")
        print("                    :")
        print("               ************")
        print("               *  GAME    *")
        print("               *  ROOM    *")
        print("               ************")
        input("Push the ENTER key to continue: ")

    def evaluate(self, verb: str, obj: str) -> None:
        """Translate the original EVALUATE SELECT CASE block into Python."""
        if self.common_command(verb, obj):
            return

        if verb in {"GO", "MOVE", "N", "S", "E", "W", "U", "D"}:
            word = verb if len(verb) == 1 else obj
            d = DIRECTION_INDEX.get(word)
            if d is None:
                print("You can't GO that way")
                return
            if self.room == 3 and d == 2 and self.flags[2] == 0:
                print("Can't enter VAULT -- Door locked!")
                return
            destination = self.movement[self.room][d]
            if destination == 0:
                print("You can't GO that way")
            else:
                self.room = destination
            return

        if verb in {"GET", "TAKE", "PLUCK", "EXTRACT", "PULL"}:
            if self.room == 5 and obj == "DUST":
                print("Try- USE BROOM.")
                return
            self.standard_get(obj)
            return

        if verb in {"PUT", "DROP", "GIVE"}:
            if obj in {"COIN", "COINS", "MONEY"}:
                print("Drop one coin at a time e.g., DROP DIME")
                return
            idx = self.carry_index(obj)
            if idx is None:
                print(f"You don't have the {obj}")
                return
            coin_values = {"QUARTER!": 25, "DIME!": 10, "NICKEL!": 5, "PENNY!": 1}
            if self.room == 1 and obj in coin_values:
                self.total_cents += coin_values[obj]
                self.inventory[idx] = "EMPTY"
                print("OK")
                if self.total_cents == 41:
                    self.game_state = 1
                return
            self.standard_drop(obj)
            return

        if verb == "READ":
            if self.room == 1:
                print("Bring coins here and DROP.")
                print(f"Total so far -- {self.total_cents} cents.")
            elif self.room == 5:
                print("USE BROOM here from time to time.")
            else:
                print("You are in the wrong room for that.")
            return

        if verb == "USE":
            idx = self.carry_index(obj)
            if idx is None:
                print("You don't have it!")
                return
            if obj == "BROOM":
                if self.room != 5:
                    print("Not here")
                elif self.flags[3] == 1:
                    print("Not again")
                else:
                    self.flags[3] = 1
                    print("You see a KEY on the clean floor!")
                    self.set_object(5, 1, "KEY")
                return
            if obj != "KEY":
                print("You can't use that!")
            elif self.room != 3:
                print("Not here!")
            elif self.flags[2] == 1:
                print("Not again!")
            else:
                self.flags[2] = 1
                self.set_object(3, 0, "OPEN DOOR*")
                print("You can now GO EAST into the vault!")
            return

        print("I don't know that VERB")

    def closing(self) -> None:
        if self.game_state == 1:
            print("\n   The crafty, but honest (for a TROLL) TROLL")
            print("takes your 41 cents and says you are free to go!\n")
            print("   You have escaped from THE CAVE OF THE TROLL!\n")
            print("      HOORAY FOR YOU!!!!")
            print(" *****   WOW!!  IS THIS EXCITING OR WHAT??  ****")
        else:
            print("\nThis game is over.")


def main() -> None:
    CaveOfTheTrollGame().run()


if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
