#!/usr/bin/env python3
"""Boardwalk by John H Doolittle — Python 3 port.

Original program and source: John H. Doolittle.
Original source copyright: Copyright 1995 by John H. Doolittle.
Original Turbo BASIC source dates from the 1990s and was updated through 1996.
The supplied project history states that the original source was released in 2023.

This program is a portable Python conversion of the original BOARDWALK text
adventure used with the "Scientific Thinking in Psychology" class. It preserves
the 33-room game world, two-word command style, inventory limits, puzzle state,
turn handling, and nearly all player-facing game text while replacing
Turbo BASIC-specific implementation details with straightforward Python 3.

IMPORTANT PORTING BOUNDARY
--------------------------
The original program also contained classroom/session reporting code that read
REPORT.DTA and appended session information to BOARDATA.TXT.  Those facilities
are deliberately NOT implemented here.  The supplied source did not include
the external REPORT.DTA data/schema or enough information to recreate the full
reporting environment safely.  The Python port therefore contains no student
name/number prompt, command-history logging, session statistics, or classroom
report-file updates.  See docs/LEGACY_REPORTING_SYSTEM.md for a historical
analysis of that removed subsystem.

SAVE FILE
---------
Python saves use JSON and a game-specific filename:
    boardwalk_by_john_h_doolittle_save.json
This avoids collisions when several different text adventures are run from the
same directory.  As in the BASIC game, the turn counter is session-local rather
than persistent; restoring a save in a new run effectively restarts that count.

SOURCE CORRECTION
-----------------
The Turbo BASIC evaluator contains CASE ",DRINK","IMBIBE".  The leading comma
is inside the first string literal and appears to make normal DRINK input
unreachable.  This port accepts DRINK and IMBIBE as the apparently intended
verbs while preserving their original response.

Python port version: 1.0.3 (2026)
Standard-library only. Tested with Python 3.10+.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


# ---------------------------------------------------------------------------
# Program identity and portability constants
# ---------------------------------------------------------------------------
# Keep the human-readable project title separate from filenames.  The title is
# used in game output and documentation, while filesystem-safe names are used
# for save data and launch scripts.
PROGRAM_TITLE = "Boardwalk by John H Doolittle"
VERSION = "1.0.3"

# Store the save beside the program, matching the simple local-file behavior of
# the original game.  The long, game-specific filename is intentional: it lets
# several converted adventures coexist in one directory without all trying to
# use a generic BOARDSAV.BAS or savegame.json.
SAVE_FILE = Path(__file__).resolve().with_name(
    "boardwalk_by_john_h_doolittle_save.json"
)
# These limits come directly from the Turbo BASIC program.  The original used
# fixed-size arrays, so keeping the same capacities makes state transitions and
# puzzle behavior easier to compare against the historical source.
MAX_TURNS = 300
INVENTORY_SIZE = 5
ROOM_OBJECT_SLOTS = 15


# ---------------------------------------------------------------------------
# Static world data
# ---------------------------------------------------------------------------
# Index 0 is deliberately unused in the room tables.  Turbo BASIC arrays in the
# source are addressed as rooms 1..33; retaining that numbering makes it much
# easier to cross-reference Python code with the original DATA statements.
ROOM_NAMES = [
    "",
    "BALLROOM", "DRESS SHOP", "JEWELRY STORE", "BASKETBALL SHOOT",
    "CRAFTS CENTER", "SHOOTING GALLERY", "ROLLER-COASTER",
    "BOARDWALK", "BOARDWALK", "BOARDWALK", "BOARDWALK", "BOARDWALK",
    "BOARDWALK", "BOARDWALK", "STORAGE ROOM", "END OF BEACH", "BEACH",
    "WHARF", "BEACH", "BEACH", "BEACH", "TIDEPOOL", "SURF", "SURF",
    "WHARF", "SURF", "SURF", "SURF", "WHARF", "FISH MARKET",
    "OCEAN FLOOR", "END OF WHARF", "SEAL ROCK",
]

# Each tuple corresponds to ROOMDESCRIBE$(room) and ROOMDES2$(room).  Original
# wording, capitalization, spelling, and period slang are retained wherever
# practical because they are part of the historical game text.
ROOM_TEXT = [
    ("", ""),
    ("The music here in the BALLROOM, though melancholy, suggests that",
     "love is in the air.  Get cracking, you matchmaker, you."),
    ("Here in the DRESS SHOP is a beautiful ballroom GOWN that just been",
     "marked down to $115 ---WOW!  Too bad you don't have that much, yet."),
    ("The JEWELER* here in the JEWELRY STORE is eyeing you very closely.",
     "Andrea's getting jumpy, keeps shouting 'I'm not a thief!'"),
    ("Here at the BASKETBALL SHOOT, you can SHOOT a BASKET  and win a ",
     "stuffed ANIMAL.  Cool!  Except that you hate stuffed animals."),
    ("It's funny that you haven't notice some sort of SIGN*  here at ",
     "the CRAFTS CENTER.  Perhaps you should return later."),
    ("Here at the SHOOTING GALLERY is an unhappy SAILOR*.  He's trying",
     "to win a stuffed ANIMAL for his date but can't SHOOT straight."),
    ("Here at the ROLLER-COASTER, you can't tell who looks the most ",
     "pale - the people getting on or the people getting off."),
    ("Here the BOARDWALK dead ends against the sheer wall of the sandstone",
     "cliff.  "),
    ("Lots of splinters in this section of the BOARDWALK  ", "  "),
    ("Excuse me!  Isn't there a dress code on this BOARDWALK?  ", "  "),
    ("A badly burned, portly gentleman just passed by on this section  ",
     "of the BOARDWALK.  Doesn't he teach at Sac State?  "),
    ("On this section of the BOARDWALK, you can still hear the screams ",
     "coming from the folks enjoying the ROLLER-COASTER*  "),
    ("All along the BOARDWALK are steps leading down to the BEACH  ", "  "),
    ("This end of the BOARDWALK ends outside a STORAGE ROOM", "  "),
    ("The LOCKER in the STORAGE ROOM is probably full of good stuff,",
     "too bad it's locked.  Andrea thinks you should find the key.  Duh!"),
    ("Here the BEACH dead ends against the cliff wall.  READ the SIGN*",
     "and REVEAL something that you'll need."),
    ("This is the section of BEACH, next to the WHARF that has the best",
     "surf in the area.  The pilings are too close to 'shoot the pier.'"),
    ("This is the beginning of the world-famous WHARF.  You wonder what",
     "keeps the rotten-looking wooden structure up."),
    ("An attractive, but poorly dressed WOMAN* sits here on the BEACH",
     "gazing disconsolately out to sea.  Is she swaying?"),
    ("As you enter this section of the BEACH you overhear someone ",
     "talking about a fraternity party.  Something about soap suds."),
    ("As you enter this section of the BEACH the STORAGE ROOM guy tells",
     "Andrea that he has a hole in his pocket.  Andrea says, 'oh.'"),
    ("At the end of the beach is a terrific TIDEPOOL, which is uncovered",
     "right now revealing a STARFISH*.  He looks crabby."),
    ("The SURF here near the cliff is too dangerous to surf.", "  "),
    ("The waves here near the WHARF curl very nicely.  Ouch, some dude",
     "just took a header off the end of his board. Ah, the taste of sand."),
    ("A wharf GUARD* is taking things from people before letting them",
     "GO SOUTH along the wharf.  Isn't that illegal?"),
    ("The SURF here is quite cold. ", "  "),
    ("Andrea is complaining about the salt water of the SURF here  ", "  "),
    ("The waves are smaller and less dangerous in this part of  ", "the surf "),
    ("This middle section of WHARF is opposite the FISH MARKET.", "   "),
    ("A somewhat downcast FISHMONGER* dominates the scene at the",
     "FISH MARKET -- unless you count the smell."),
    ("The water here on the OCEAN FLOOR is quite clear and pleasant.",
     " You see something that a STARFISH* could go for."),
    ("Here at the end of the WHARF you can see SEAL ROCK to the south,",
     "but you can't GO there until you MAKE a BRIDGE.  Is that a pelican?"),
    ("Here on SEAL ROCK you see a most forlorn PELICAN* who is hope-",
     "lessly tangled in some fishing LINE.  UNTANGLE him, please."),
]

# Movement table copied from the BASIC DATA block.  Each row has six columns
# in this exact order: NORTH, SOUTH, EAST, WEST, UP, DOWN.  A zero means there
# is no exit in that direction.  Row 0 is a sentinel matching the room tables.
MOVEMENT = [
    [0, 0, 0, 0, 0, 0],
    [0, 8, 0, 0, 0, 0],
    [0, 9, 0, 0, 0, 0],
    [0, 10, 0, 0, 0, 0],
    [0, 11, 0, 0, 0, 0],
    [0, 12, 0, 0, 0, 0],
    [0, 13, 0, 0, 0, 0],
    [0, 14, 0, 0, 0, 0],
    [1, 0, 9, 0, 0, 16],
    [2, 0, 10, 8, 1, 17],
    [3, 0, 11, 9, 0, 18],
    [4, 0, 12, 10, 0, 19],
    [5, 0, 13, 11, 0, 20],
    [6, 0, 14, 12, 0, 21],
    [7, 0, 15, 13, 0, 0],
    [0, 0, 0, 14, 0, 0],
    [0, 23, 17, 0, 8, 0],
    [0, 24, 18, 16, 9, 0],
    [0, 25, 19, 17, 10, 0],
    [0, 26, 20, 18, 11, 0],
    [0, 27, 21, 19, 12, 0],
    [0, 28, 22, 20, 13, 0],
    [0, 0, 0, 21, 0, 0],
    [16, 0, 0, 0, 0, 0],
    [17, 0, 0, 0, 0, 0],
    [18, 29, 0, 0, 0, 0],
    [19, 0, 0, 0, 0, 0],
    [20, 0, 0, 0, 0, 0],
    [21, 0, 0, 0, 0, 0],
    [25, 32, 30, 0, 0, 0],
    [0, 0, 0, 29, 0, 0],
    [0, 0, 0, 0, 29, 0],
    [29, 33, 0, 0, 0, 0],
    [32, 0, 0, 0, 0, 0],
]

# The BASIC parser normalizes several convenient object spellings before the
# command reaches the evaluator.  In particular, an asterisk marks scenery or
# other objects that can be referenced but not carried.
OBJECT_ALIASES = {
    "SIGN": "SIGN*", "MAN": "MAN*", "JEWELER": "JEWELER*",
    "BALL": "BASKETBALL", "SAILOR": "SAILOR*",
    "MACHINE": "VENDING-MACHINE*", "RECYCLER": "RECYCLER*",
    "LOCKER": "LOCKER*", "WOOD": "DRIFTWOOD", "WOMAN": "WOMAN*",
    "CAN": "CANS", "STARFISH": "STARFISH*", "LADDER": "LADDER*",
    "FISHMONGER": "FISHMONGER*", "PELICAN": "PELICAN*",
    "GUARD": "GUARD*", "BOARD": "SURFBOARD",
}

# Translate both full direction names and one-letter abbreviations into the
# movement-table column number used by MOVEMENT.
DIRECTION_INDEX = {
    "NORTH": 0, "N": 0, "SOUTH": 1, "S": 1,
    "EAST": 2, "E": 2, "WEST": 3, "W": 3,
    "UP": 4, "U": 4, "DOWN": 5, "D": 5,
}
DIRECTION_NAMES = ["NORTH", "SOUTH", "EAST", "WEST", "UP", "DOWN"]


@dataclass
class BoardwalkGame:
    """Hold all mutable game state and implement the Boardwalk game engine.

    The original Turbo BASIC program relies heavily on SHARED arrays and global
    variables.  A dataclass provides a clearer Python equivalent: every piece
    of mutable state belongs to one game instance, while immutable room data is
    kept at module scope above.

    Flag numbers intentionally match the original program.  Important flags:

    * ``flags[1]``  - game state: 0 running, 1 won, 2 quit/turn limit.
    * ``flags[2]``  - bridge to Seal Rock has been made.
    * ``flags[3]``  - pelican has been untangled.
    * ``flags[4]``  - fish has been swapped at the fish market.
    * ``flags[5]``  - basketball-shot marker (the BASIC source never sets it).
    * ``flags[6]``  - stuffed animal has been given to the sailor.
    * ``flags[7]``  - driftwood has been revealed.
    * ``flags[8]``  - ballroom dancer/man has been revealed.
    * ``flags[9]``  - storage-room locker has been unlocked.
    * ``flags[11]`` - Andrea's hiccups have been cured by the coaster ride.
    * ``flags[12]`` - wharf guard has been satisfied with the orange.
    * ``flags[13]`` - storage-room exit door is locked.
    * ``flags[18]`` - MEDAL word puzzle unavailable/completed state.
    * ``flags[19]`` - orange has been revealed.
    * ``flags[20]`` - CANS word puzzle completed state.
    * ``flags[29]`` - OYSTER word puzzle unavailable/completed state.

    ``described`` is the Python equivalent of DESCRIBEFLAG(): a room receives
    its long description the first time it is seen and a shorter location name
    on later visits.
    """

    # The historical starting location is room 7, the roller-coaster.
    room: int = 7
    turn_number: int = 0
    flags: list[int] = field(default_factory=lambda: [0] * 34)
    inventory: list[str] = field(default_factory=lambda: ["EMPTY"] * INVENTORY_SIZE)
    room_objects: list[list[str]] = field(
        default_factory=lambda: [["EMPTY"] * ROOM_OBJECT_SLOTS for _ in range(34)]
    )
    described: list[bool] = field(default_factory=lambda: [False] * 34)
    total_paid: int = 0

    def __post_init__(self) -> None:
        """Populate initial inventory, puzzle gating flags, and room objects.

        Dataclass default factories create empty containers first.  This hook
        then applies the non-empty initial state from the BASIC OTHERS and
        INVENTORY routines.
        """
        # The surfboard begins in the fifth inventory slot exactly as in BASIC.
        self.inventory[-1] = "SURFBOARD"
        self.flags[18] = 1
        self.flags[29] = 1
        self._initialize_objects()

    @property
    def game_state(self) -> int:
        """Return the original FLAG(1) game-state value."""
        return self.flags[1]

    @game_state.setter
    def game_state(self, value: int) -> None:
        """Update FLAG(1) through a readable Python property."""
        self.flags[1] = value

    def _initialize_objects(self) -> None:
        """Load the original room/object placement DATA into fixed slots.

        BASIC stores room objects in ``ROOMOBJECT$(room, slot)`` with 15 slots
        per room.  The DATA block is ordered by slot, so assigning each new
        object to the next unused slot reproduces the same layout without
        embedding slot numbers redundantly in every tuple.
        """
        placements = [
            (1, "SIGN*"), (1, "EMPTYMAN*"), (2, "EMPTYGOWN"),
            (3, "JEWELER*"), (4, "EMPTYBASKETBALL"), (5, "EMPTYSIGN*"),
            (6, "SAILOR*"), (13, "EMPTYSIGN*"), (13, "EMPTYVENDING-MACHINE"),
            (14, "RECYCLER*"), (15, "LOCKER*"), (15, "EMPTYSCUBA"),
            (15, "EMPTYWETSUIT"), (15, "EMPTYFIN"), (15, "EMPTYSAWBUCK"),
            (15, "EMPTYC-NOTE"), (16, "SIGN*"), (16, "EMPTYDRIFTWOOD"),
            (19, "WOMAN*"), (20, "EMPTYCANS"), (22, "STARFISH*"),
            (22, "EMPTYSHELL*"), (29, "EMPTYLADDER*"), (30, "SIGN*"),
            (30, "FISHMONGER*"), (30, "EMPTYFISH*"), (31, "OYSTER"),
            (31, "LADDER*"), (33, "PELICAN*"), (33, "EMPTYFISH"),
            (7, "SIGN*"), (32, "EMPTYBRIDGE*"), (33, "BRIDGE*"),
            (9, "SIGN*"), (10, "SIGN*"), (10, "EMPTYORANGE"),
            (25, "GUARD*"), (15, "EMPTYSIGN*"), (15, "EMPTYKEY*"),
        ]
        next_slot = [0] * 34
        for room, obj in placements:
            slot = next_slot[room]
            self.room_objects[room][slot] = obj
            next_slot[room] += 1

    def intro(self) -> None:
        """Display the original introductory story and command instructions."""
        print(f"\n              {PROGRAM_TITLE.upper()}\n")
        print("  Okay, here's the deal:  Your seriously bitchin' poem,")
        print("'Surf's up, dude!' won the Surfer's Open Poetry Contest and")
        print("now you have the first prize: King Kamehameha's original,")
        print("humungously long, wooden surfboard.  Excellant!  Unfortunately,")
        print("you can't try it out -- no wax!  Bummer!")
        print("  You'll just have to wander around the BOARDWALK doing good")
        print("until virtue is rewarded and you happen upon some wax.  Hurry")
        print("though -- that storm out in the Pacific has stirred up some")
        print("kicker waves.  Tubular!\n")
        print("    Give COMMANDs as VERB then OBJECT, Such as GO NORTH,")
        print("READ SIGN, RIDE ROLLER-COASTER*, CLIMB LADDER*, SHOOT BASKET,")
        print("UNTANGLE PELICAN*, GET SCUBA, PAY SAWBUCK, PAY FIN,")
        print("PAY C-NOTE, MAKE BRIDGE, SWAP FISH, DEPOSIT BUCK, etc.")
        print("    Exceptions to this two-word sentence rule are single-")
        print("letter commands such as N to GO NORTH, and U to GO UP.")
        print("    P.S. Don't try to get objects ending in an *, e.g., SAFE*,")
        print("as they are quite unobtainable.\n")
        input("If you're through taking notes, press the Enter key to begin")

    def run(self) -> None:
        """Run turns until the player wins, quits, or reaches 300 turns.

        The turn counter remains an in-memory/session value and is deliberately
        not written to the save file.  That mirrors the BASIC behavior: the old
        game explicitly told the player near turn 300 to save, quit, restart,
        and restore, which reset the per-run counter.
        """
        print("ONE MOMENT PLEASE....")
        self.intro()

        while self.game_state == 0:
            self.turn_number += 1
            if self.turn_number == 295:
                print("\a\a\aType SAVE GAME and then QUIT")
                print("You can then return to this spot later with RESTORE GAME.")
                print("Please forgive the necessary inconvenience.")
            if self.turn_number >= MAX_TURNS:
                self.game_state = 2
                break

            auto_event = self.describe()
            if self.game_state != 0:
                break
            if auto_event:
                continue

            verb, obj = self.read_command()
            self.evaluate(verb, obj)

        self.closing()

    def describe(self) -> bool:
        """Describe the location and process automatic room-entry exchanges.

        Returns ``True`` when an automatic event consumed the turn before the
        player should be prompted for another command.  This replaces BASIC's
        FLAG(14), which was used as an "exit/refresh screen" signal.
        """
        print("\n")
        if self.described[self.room]:
            print(f"You are at the  {ROOM_NAMES[self.room]}")
        else:
            print(ROOM_TEXT[self.room][0])
            print(ROOM_TEXT[self.room][1])
            self.described[self.room] = True

        exits = [DIRECTION_NAMES[i] for i, dest in enumerate(MOVEMENT[self.room]) if dest]
        print("The noticeable exits are: " + (" ".join(exits) if exits else "none"))

        visible = [obj for obj in self.room_objects[self.room] if not obj.startswith("EMPTY")]
        print("The noticeable objects are: " +
              ("   ".join(visible) if visible else "noticeably absent!"))

        carried = [obj for obj in self.inventory if obj != "EMPTY"]
        print("You are carrying: " + ("   ".join(carried) if carried else "nothing at all."))

        clues = {18: ("OLYMPIC", "MEDAL"), 20: ("BEER", "CANS"), 29: ("CLAM", "OYSTER")}
        if self.room in clues and self.flags[self.room] == 0:
            clue, word = clues[self.room]
            print(f"\nAndrea says that she's thinking of a {len(word)}-letter word")
            print(f"that has something to do with {clue}.")
            print("If you would like to guess what the word is, type GUESS followed")
            print("by your guess, for example, GUESS COW")

        # Original DESCRIBE performs several automatic exchanges on room entry.
        if self.room == 25 and self.carry_index("ORANGE") is not None:
            idx = self.carry_index("ORANGE")
            assert idx is not None
            self.inventory[idx] = "EMPTY"
            self.flags[12] = 1
            self._set_object(25, 0, "EMPTY")
            print("\nThe GUARD* takes the ORANGE and wanders off.  Creep.")
            return True

        if self.room == 14 and self.carry_index("CANS") is not None:
            idx = self.carry_index("CANS")
            assert idx is not None
            self.inventory[idx] = "BUCK"
            self._set_object(14, 0, "EMPTY")
            print("\nThe RECYCLER* glommed on to the CANS and slipped you a BUCK.  Cool!")
            return True

        if self.room == 21 and self.carry_index("DETECTOR") is not None:
            idx = self.carry_index("DETECTOR")
            assert idx is not None
            self.inventory[idx] = "KEY"
            print("\nYou detected and picked up a KEY.  Promising!")
            print("Just then the rental guy came by and took back the overdue")
            print("DETECTOR.  Andrea says she doesn't remember anything about")
            print("a time limit.  Da noive a da guy!")
            return True

        if self.room == 22 and self.carry_index("OYSTER") is not None:
            idx = self.carry_index("OYSTER")
            assert idx is not None
            self.inventory[idx] = "PEARL"
            print("\nYou slip momentarily in the TIDEPOOL, dropping the OYSTER into the")
            print("water.  In a flash, the STARFISH has it pried open and consumed,")
            print("(that was disgusting), leaving you with only the PEARL.  Yes!")
            return True

        if self.room == 3 and self.carry_index("PEARL") is not None:
            idx = self.carry_index("PEARL")
            assert idx is not None
            self.inventory[idx] = "C-NOTE"
            print("\nThe JEWELER's on you like cheese on a burger when he sees the")
            print("PEARL.  Before you can react, he's taken the PEARL and given")
            print("you $100.  Andrea asks if it's dress time.")
            return True

        if self.room == 19 and self.carry_index("GOWN") is not None:
            idx = self.carry_index("GOWN")
            assert idx is not None
            self.inventory[idx] = "EMPTY"
            self.game_state = 1
            print("\nThe WOMAN*'s face lights up when she sees the GOWN that")
            print("you and Andrea hand her.  After thanking you profusely,")
            print("she sprints off in the direction of the changing room.\n")
            print("#################################################\n")
            print("You follow her to the BALLROOM in time to see the")
            print("happy couple dancing the waltz.  Whatever the waltz is.")
            print("The MAN* turns out to be ex-surfing champ Blackjack Brown,")
            print("who tosses you the wax you need to surf your best.  Dude.")
            return True

        if self.flags[11] == 0:
            print("Andrea has the hiccups -- wants to tell you something - but can't!")
        return False

    def read_command(self) -> tuple[str, str]:
        """Read and normalize one command using the original two-word grammar.

        Input is case-insensitive.  A command may contain one word (for example
        ``N`` or ``INVENTORY``) or exactly two words (``READ SIGN``).  The BASIC
        game rejected additional words rather than trying to infer intent; this
        port keeps that restriction.
        """
        while True:
            raw = input("\n*****************************************************************\nCOMMAND: ").strip()
            if not raw:
                continue
            upper = raw.upper()
            parts = upper.split()
            if len(parts) > 2:
                print("Two words only, please.")
                continue
            verb = parts[0]
            obj = parts[1] if len(parts) == 2 else ""
            obj = OBJECT_ALIASES.get(obj, obj)
            return verb, obj

    def present_index(self, obj: str) -> Optional[int]:
        """Return the object's slot in the current room, or ``None``."""
        try:
            return self.room_objects[self.room].index(obj)
        except ValueError:
            return None

    def carry_index(self, obj: str) -> Optional[int]:
        """Return the object's inventory slot, or ``None`` if not carried."""
        try:
            return self.inventory.index(obj)
        except ValueError:
            return None

    def _set_object(self, room: int, slot: int, value: str) -> None:
        """Replace one fixed room-object slot during a puzzle transition."""
        self.room_objects[room][slot] = value

    def _first_empty_inventory(self) -> Optional[int]:
        """Find space for a carried object while preserving the 5-item limit."""
        try:
            return self.inventory.index("EMPTY")
        except ValueError:
            return None

    def _first_empty_room_slot(self, room: int) -> Optional[int]:
        """Find a free object slot in ``room`` for DROP/PUT/GIVE."""
        try:
            return self.room_objects[room].index("EMPTY")
        except ValueError:
            return None

    def evaluate(self, verb: str, obj: str) -> None:
        """Execute a normalized verb/object command.

        This method is the Python counterpart of the large BASIC ``EVALUATE``
        SELECT CASE block.  Branch order is intentionally close to the source
        so maintainers can compare the two implementations puzzle by puzzle.
        """
        # General commands -------------------------------------------------
        if verb in {"QUIT", "Q"}:
            self.game_state = 2
            return

        if verb == "SAVE":
            if obj != "GAME":
                print("SAVE GAME")
            else:
                self.save_game()
                print(f"OK - saved to {SAVE_FILE}")
            return

        if verb == "RESTORE":
            if obj != "GAME":
                print("Try RESTORE GAME")
            else:
                try:
                    self.restore_game()
                    print(f"OK - restored from {SAVE_FILE}")
                except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
                    print(f"Unable to restore game: {exc}")
            return

        if verb in {"INVENTORY", "I"}:
            carried = [item for item in self.inventory if item != "EMPTY"]
            print("   YOU CARRY: " + ("   ".join(carried) if carried else "NOTHING AT ALL"))
            return

        if verb in {"GO", "MOVE", "N", "S", "E", "W", "U", "D"}:
            direction_word = verb if len(verb) == 1 else obj
            if direction_word not in DIRECTION_INDEX:
                print("You can't go that way.")
                return
            d = DIRECTION_INDEX[direction_word]
            if d == 1 and self.room == 32 and self.flags[2] == 0:
                print("You'll need to MAKE a BRIDGE to GO SOUTH")
                return
            if d == 1 and self.room == 25 and self.flags[12] == 0:
                print("The GUARD* wants a piece of fruit first.  Shakedown.")
                return
            if d == 3 and self.room == 15 and self.flags[13] == 1:
                print("Can't the DOOR's locked.  Andrea says: Try - READ SIGN*")
                return
            if d == 1 and self.room == 7 and self.flags[11] == 0:
                print("Help Andrea with her hiccups before moving on.")
                return
            destination = MOVEMENT[self.room][d]
            if destination == 0:
                print("You can't go that way.")
            else:
                self.room = destination
            return

        # Inventory manipulation ------------------------------------------
        if verb in {"GET", "TAKE"}:
            if obj == "SURFBOARD":
                print("Leave it here until you get some wax")
                return
            room_idx = self.present_index(obj)
            if room_idx is None:
                print(f"I DON'T SEE  {obj}")
                return
            if obj.endswith("*"):
                print("I CAN'T HANDLE IT")
                return
            inv_idx = self._first_empty_inventory()
            if inv_idx is None:
                print("You're carrying too much.  Drop something first.")
                return
            self.inventory[inv_idx] = obj
            self.room_objects[self.room][room_idx] = "EMPTY"
            print("GOT IT")
            return

        if verb in {"PUT", "DROP", "GIVE"}:
            if obj == "SURFBOARD":
                print("Andrea thinks you'll need it.")
                return
            if obj == "FISH":
                print("Try - SWAP FISH")
                return
            if obj == "BASKETBALL":
                print("Try - SHOOT BASKET")
                return
            if obj == "ANIMAL" and self.room == 6 and self.flags[6] == 0:
                idx = self.carry_index("ANIMAL")
                if idx is not None:
                    self.inventory[idx] = "KNIFE"
                    self.flags[6] = 1
                    self._set_object(6, 0, "EMPTY")
                    print("The grateful sailor runs off to find his date, but not")
                    print("before giving you his swell pocket KNIFE!")
                    return
            if obj in {"C-NOTE", "SAWBUCK", "FIN"}:
                print("Try PAY -- Andrea fears you'll lose them.")
                return
            idx = self.carry_index(obj)
            if idx is None:
                print(f"You don't have the {obj}")
                return
            slot = self._first_empty_room_slot(self.room)
            if slot is None:
                print("This room is full; take it elsewhere")
                return
            self.room_objects[self.room][slot] = obj
            self.inventory[idx] = "EMPTY"
            print("OK")
            return

        # Observation / puzzle verbs -------------------------------------
        if verb == "READ":
            if self.present_index(obj) is None:
                print(f"I don't see the {obj}")
                return
            self.read_sign()
            return

        # Original Turbo BASIC has CASE ",DRINK","IMBIBE".  The leading
        # comma appears to be an accidental character inside the DRINK token, making
        # normal DRINK input unreachable.  Accept the intended DRINK and IMBIBE verbs.
        if verb in {"DRINK", "IMBIBE"}:
            print("Andrea says that you are not thirsty.")
            return

        if verb == "GUESS":
            self.guess_word(obj)
            return

        if verb == "PLAY":
            print("Andrea warns that we have no time for such foolishness.")
            return
        if verb == "OPEN":
            print("Try  --- UNLOCK LOCKER" if self.room == 15 else "Doesn't work.")
            return
        if verb == "CLOSE":
            print("Andrea thinks you should leave it open.")
            return
        if verb == "BREAK":
            print("Andrea is sulking.  She hates violence.")
            return
        if verb == "DIG":
            print("It's hopeless.  This is a job for a metal DETECTOR.")
            return
        if verb == "USE":
            print("To do what?  Be more specific.")
            return

        # Storage-room / diving sequence ---------------------------------
        if verb == "UNLOCK":
            if self.carry_index("KEY") is None:
                print("Get the key first.")
            elif self.room != 15:
                print("Not here")
            elif self.flags[9] == 1:
                print("Done that.")
            else:
                self.flags[9] = 1
                self._set_object(15, 1, "SCUBA")
                self._set_object(15, 2, "WETSUIT")
                idx = self.carry_index("KEY")
                assert idx is not None
                self.inventory[idx] = "EMPTY"
                print("You see a WETSUIT and SCUBA in the LOCKER.  The KEY is stuck.")
                print("Oh great, the door just slammed shut locking.")
                print("Andrea thinks you should READ the SIGN*.")
                self._set_object(15, 6, "SIGN*")
                self._set_object(15, 7, "KEY*")
                self.flags[13] = 1
            return

        if verb == "PICK":
            print("Relax kid ---  Houdini you're not.")
            return

        if verb == "CLIMB":
            if self.room == 31:
                print("Up you go!  Watch out for the bends.")
                self.room = 29
            elif self.room != 29:
                print("Not here.")
            elif self.carry_index("WETSUIT") is None:
                print("The water is cold, GET a WETSUIT.")
            elif self.carry_index("SCUBA") is None:
                print("At this depth, you'll need diving equipment (SCUBA)")
            else:
                self.room = 31
                print("A little awkward -- but OK")
            return

        if verb == "DEPOSIT":
            if obj != "BUCK":
                print("Andrea says that the only thing you DEPOSIT is the BUCK")
            elif self.room != 13:
                print("Not here.")
            else:
                idx = self.carry_index("BUCK")
                if idx is None:
                    print("Andrea says you need to GET the BUCK first.")
                else:
                    self.inventory[idx] = "DETECTOR"
                    print("You now carry a fine metal DETECTOR.  It says:")
                    print("For BEACH use only.")
            return

        if verb == "PAY":
            self.pay(obj)
            return

        # World-specific actions -----------------------------------------
        if verb == "RIDE":
            if self.room != 7:
                print("Not here.")
            elif self.flags[11] == 1:
                print("The ROLLER-COASTER* is closed for cleaning.")
            else:
                self.flags[11] = 1
                self._set_object(4, 0, "BASKETBALL")
                print("You and Andrea have never been so scared.  Andrea's hiccups are")
                print("definitely gone.  She says she wants to see you SHOOT a BASKET.")
            return

        if verb == "UNTANGLE":
            if self.room != 33:
                print("Not here.")
            elif self.flags[3] == 1:
                print("Not again.")
            else:
                self.flags[3] = 1
                self._set_object(33, 0, "LINE")
                self._set_object(33, 1, "FISH")
                print("Ain't that the darndest thing -- the grateful PELICAN has gone")
                print("off and returned with lots of smelly FISH.  Imagine your pleasure.")
            return

        if verb == "IMAGINE":
            print("Cute --- very cute.")
            return

        if verb == "SWAP":
            if self.room != 30:
                print("Not here.")
            elif self.flags[4] == 1:
                print("Not again.")
            else:
                idx = self.carry_index("FISH")
                if idx is None:
                    print("GET the FISH first.")
                else:
                    self.flags[4] = 1
                    self.inventory[idx] = "FIN"
                    self._set_object(30, 1, "FISH*")
                    print("The nice FISHMONGER has given you a FIN ($5) for the FISH.")
            return

        if verb == "SHOOT":
            if self.room != 4:
                print("Not here.")
            elif self.flags[5] == 1:
                print("Not again.")
            else:
                idx = self.carry_index("BASKETBALL")
                if idx is None:
                    print("GET the BASKETBALL first.")
                else:
                    print("Nothing but net!  You coulda been a contenda!  Your reward is a")
                    print("nice stuffed ANIMAL.  Andrea turns away - she's allergic.")
                    self.inventory[idx] = "ANIMAL"
                    # Original source never sets FLAG(5); preserve repeat behavior only if
                    # another basketball somehow exists. In normal play it does not.
            return

        if verb == "REVEAL":
            self.reveal(obj)
            return

        if verb == "MAKE":
            self.make(obj)
            return

        if verb == "OFFER":
            if self.room != 25:
                print("Not here")
            elif self.flags[12] == 1:
                print("Not again")
            elif obj != "ORANGE":
                print("Not that.")
            else:
                idx = self.carry_index("ORANGE")
                if idx is None:
                    print("You don't have it.")
                else:
                    self.flags[12] = 1
                    self._set_object(25, 0, "EMPTY")
                    self.inventory[idx] = "EMPTY"
                    print("The GUARD* wanders off eating the ORANGE without saying thanks.")
            return

        if verb == "TRY":
            if self.room != 15:
                print("Not here")
            elif self.flags[13] == 0:
                print("No need")
            else:
                combo = "DUDDU"
                if len(obj) != 5 or any(ch not in "UD" for ch in obj):
                    print("Try - TRY UDUDU or some such.")
                else:
                    if obj == combo:
                        self.flags[13] = 0
                        print("The door swings gently open.  Andrea says --well done")
                    else:
                        hits = sum(a == b for a, b in zip(obj, combo))
                        print(f"You hear the lock mechanism whir and click {hits} times.")
            return

        if verb in {"KILL", "MURDER", "RAPE", "DESTROY", "ASSAULT"}:
            print("Your mom is right - you watch entirely too much tv.")
            return

        print("Andrea says to try another verb.")

    def read_sign(self) -> None:
        """Print the room-specific sign message for the current location."""
        if self.room == 5:
            print("It says: Bring DRIFTWOOD, LINE, and a KNIFE here and")
            print("type MAKE MOBILE.  We have buyers standing by!  Do it now!")
        elif self.room == 7 and self.flags[11] == 0:
            print("The sign says: To ride on the big dipper, type")
            print("RIDE ROLLER-COASTER*   The first ride is free.")
        elif self.room == 7:
            print("It says:  Closed for cleaning.")
        elif self.room == 1:
            print("It says: Solve the following riddle and REVEAL the object,")
            print("e.g., REVEAL ROMANCER.  Here's the riddle:")
            print("     I rhyme well with PRANCER,")
            print("     but don't rhyme well with CUPID;")
            print("     You move to the music,")
            print("     and try not to look stupid.")
        elif self.room == 30:
            print("It says: Will pay cash for FISH - 5 fins for a fin.")
            print("Bring FISH here and type SWAP FISH")
        elif self.room == 16:
            print("It says: REVEAL something that is nine letters long and")
            print("frequently found on ocean beaches.")
        elif self.room == 13:
            print("It says: DEPOSIT BUCK here to rent a metal DETECTOR")
        elif self.room == 9:
            print("It says: If you should REVEAL APPLE then the DRESS SHOP")
            print("is west of the JEWELRY STORE.")
        elif self.room == 10:
            print("It says: If you should REVEAL ORANGE then the JEWELRY")
            print("STORE is east of the CRAFTS CENTER.")
        elif self.room == 15:
            print("It says: The door lock is a 5 switch (Up or Down) combination")
            print("To open, try different combinations of U and D: e.g.,")
            print("TRY UDUDU or TRY DDDUD.  Then, listen closely to hear the")
            print("number of clicks coming from the lock mechanism.  Five")
            print("clicks and the door will swing open.  Good luck.")
        else:
            print("Andrea says that we're in the wrong room for that.")

    def guess_word(self, obj: str) -> None:
        """Run one of Andrea's three letter-membership word puzzles.

        A wrong guess reports how many letters from the guess occur somewhere
        in the target word.  The algorithm intentionally mirrors the source;
        it is not Wordle-style positional scoring and repeated letters are not
        de-duplicated beyond the BASIC logic.
        """
        clues = {18: "MEDAL", 20: "CANS", 29: "OYSTER"}
        if self.room not in clues:
            print("Andrea says that this isn't the place for that.")
            return
        if self.flags[self.room] == 1:
            print("Andrea says that you're done with this one.")
            return
        word = clues[self.room]
        if len(obj) != len(word):
            print(f"Andrea says that she's thinking of a {len(word)}-letter word.  Try again.")
            return
        if obj == word:
            self.flags[self.room] = 1
            self.word_message()
            return
        hits = sum(1 for ch in obj if ch in word)
        print(f"Andrea says that {hits} letter(s) of your word")
        print("are also found in her word.  Try again.")

    def word_message(self) -> None:
        """Apply the world-state reward for a successfully guessed word."""
        if self.room == 20:
            self._set_object(20, 0, "CANS")
            self.flags[18] = 0
            print("Andrea asks if you noticed how many CANS people strew about.  Strew?")
        elif self.room == 18:
            self._set_object(13, 0, "SIGN*")
            self._set_object(13, 1, "VENDING-MACHINE*")
            self.flags[29] = 0
            print("Andrea suggests you DEPOSIT the BUCK at the VENDING-MACHINE*")
            print("and rent a metal DETECTOR")
        elif self.room == 29:
            self._set_object(29, 0, "LADDER*")
            print("Andrea suggests you CLIMB LADDER* down to the OYSTER.")

    def pay(self, obj: str) -> None:
        """Pay money objects toward the $115 gown in the dress shop."""
        if self.room != 2:
            print("Not here.")
            return
        idx = self.carry_index(obj)
        if idx is None:
            print(f"You don't have the {obj}")
            return
        value = {"C-NOTE": 100, "SAWBUCK": 10, "FIN": 5}.get(obj)
        self.inventory[idx] = "EMPTY"
        if value is not None:
            self.total_paid += value
        print(f"The total paid so far is {self.total_paid} dollars.")
        print(f"Additional needed for GOWN = {115 - self.total_paid} dollars.")
        if self.total_paid == 115:
            self.inventory[idx] = "GOWN"
            self._set_object(2, 0, "EMPTY")
            print("\nThe shopkeeper takes the last of your money and")
            print("gives you the beautiful ballroom GOWN.")
        elif value is None:
            print("That's not for that.")

    def reveal(self, obj: str) -> None:
        """Handle riddle/reveal interactions in rooms 1, 9, 10, and 16."""
        if self.room not in {1, 9, 10, 16}:
            print("Not here.")
            return
        if self.room == 16:
            if self.flags[7] == 1:
                print("Not again.")
            elif len(obj) != 9:
                print("REVEAL a word 9 letters long, please.")
            elif obj != "DRIFTWOOD":
                print("No, try again.")
            else:
                self._set_object(16, 1, "DRIFTWOOD")
                self.flags[7] = 1
                print("Andrea wonders why you hadn't notice the DRIFTWOOD and")
                print("bets that you could MAKE a swell MOBILE with it at the")
                print("CRAFTS CENTER.")
                self._set_object(5, 0, "SIGN*")
            return
        if self.room == 1:
            if self.flags[8] == 1:
                print("Not again.")
            elif obj != "DANCER":
                print("No, try again.")
            else:
                self.flags[8] = 1
                self._set_object(1, 1, "MAN*")
                print("Andrea notices the forlorn figure of a MAN* dancing alone.")
            return
        if self.room == 9:
            if obj != "APPLE":
                print("I'm confused - READ SIGN*")
            else:
                print("Andrea thinks you fell for an AFFIRMING THE CONSEQUENT")
                print("fallacy.  Look over that section of the workbook.")
            return
        if self.room == 10:
            if self.flags[19] == 1:
                print("Not again.")
            elif obj != "ORANGE":
                print("I'm confused -- READ the SIGN*")
            else:
                self._set_object(10, 1, "ORANGE")
                self.flags[19] = 1
                print("Andrea suggests we OFFER the ORANGE to the GUARD*")

    def make(self, obj: str) -> None:
        """Build either the craft-center mobile or the Seal Rock bridge."""
        if self.room not in {5, 32}:
            print("Not here.")
            return
        if self.room == 32:
            if self.flags[2] == 1:
                print("It's been done.")
                return
            idx = self.carry_index("SURFBOARD")
            self._set_object(32, 0, "BRIDGE*")
            if idx is None:
                print("WEIRD")
                return
            self.inventory[idx] = "EMPTY"
            print("The huge SURFBOARD makes a nice BRIDGE and you can now GO SOUTH.")
            self.flags[2] = 1
            return

        driftwood = self.carry_index("DRIFTWOOD")
        if driftwood is None and self.flags[7] == 0:
            print("REVEAL object on BEACH first.")
            return
        if driftwood is None:
            print("GET the DRIFTWOOD.")
            return
        line = self.carry_index("LINE")
        if line is None:
            print("GET some LINE first.")
            return
        knife = self.carry_index("KNIFE")
        if knife is None:
            print("Andrea says you'll need a KNIFE.")
            return
        self.inventory[driftwood] = "EMPTY"
        self.inventory[line] = "EMPTY"
        self.inventory[knife] = "SAWBUCK"
        print("The owner quickly sold your excellent MOBILE, giving you")
        print("a sawbuck ($10).  Is there no end to your talent?  Don't speak.")

    def save_game(self) -> None:
        """Write gameplay state to the game-specific JSON save file.

        Only information needed to resume the adventure is serialized.  No
        identity, command history, classroom metrics, timestamps, or statistics
        are collected.  ``turn_number`` is intentionally omitted because the
        original BASIC save format did not persist TURNNUMBER; restarting and
        restoring therefore reset the session-local 300-turn counter.
        """
        data = {
            "format": "boardwalk-python-save-v1",
            "program": PROGRAM_TITLE,
            "version": VERSION,
            "room": self.room,
            "inventory": self.inventory,
            "room_objects": self.room_objects,
            "flags": self.flags,
            "described": self.described,
            "total_paid": self.total_paid,
        }
        SAVE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def restore_game(self) -> None:
        """Restore gameplay state previously written by :meth:`save_game`.

        The current session's turn counter is left untouched, matching the
        original program's non-persistent TURNNUMBER behavior.
        """
        data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        if data.get("format") != "boardwalk-python-save-v1":
            raise ValueError("unsupported save-file format")

        self.room = int(data["room"])
        self.inventory = list(data["inventory"])
        self.room_objects = [list(row) for row in data["room_objects"]]
        self.flags = [int(x) for x in data["flags"]]
        self.described = [bool(x) for x in data.get("described", [False] * 34)]
        self.total_paid = int(data["total_paid"])

    def closing(self) -> None:
        """Display the end-of-game message.

        The original CLOSING routine also updated REPORT.DTA and BOARDATA.TXT.
        Those classroom/session-reporting operations are intentionally absent.
        """
        print("\n")
        if self.game_state == 1:
            print(" *****   HOORAY FOR YOU!!  YOU'VE WON THE GAME!!  ****")
        elif self.turn_number >= MAX_TURNS:
            print("The 300-turn limit has been reached.")
        else:
            print("Game ended.")

        print(f"This game is over; run boardwalk.py to play {PROGRAM_TITLE} again.")


def main() -> None:
    """Create one game instance and enter its interactive command loop."""
    BoardwalkGame().run()


if __name__ == "__main__":
    main()
