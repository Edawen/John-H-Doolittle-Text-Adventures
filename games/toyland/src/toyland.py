#!/usr/bin/env python3
"""Toyland by John H Doolittle — Python 3 port.

Original program/source: John H. Doolittle.  The supplied Turbo BASIC source
began as the TROLL framework, was developed into TOYLAND during 1995-1996, and
was released publicly in 2023 according to the supplied project description.

The player explores an eight-room toy factory, helps the low-battery android
Andrea recall a word, reveals four toys, trades them for a charger, then charges
Andrea's batteries.  Room layout, parser rules, inventory limits, puzzles,
object aliases, and the 300-turn limit are preserved.

All classroom/session data collection has been removed from the active Python
program: no LOGON/name-number prompt, command-history capture, REPORT.DTA,
TOYDATA.TXT, timing/statistics, GUESSNUMB reporting, or LOGIC$ logging remains.

Python port version: 1.0.1 (2026). Standard-library only.
"""
from __future__ import annotations

from adventure_engine import AdventureBase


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
# Flag meanings inherited from TOYLAND.BAS include 1 game state, 2 Andrea's
# word/sign puzzle, and 13 the first guard-room event.  ``toy_count`` is the
# gameplay portion of BASIC TOTAL; classroom guess/logging counters are gone.
PROGRAM_TITLE = "Toyland by John H Doolittle"
VERSION = "1.0.1"
SAVE_FILENAME = "toyland_by_john_h_doolittle_save.json"

ROOM_NAMES = [
    "", "ENTRYWAY", "JUNK HEAP", "UPPER HALL", "GUARD ROOM",
    "DESIGN ROOM", "LOWER HALL", "STORAGE ROOM", "MEETING ROOM",
]
MOVEMENT = [
    [0, 0, 0, 0, 0, 0],
    [0, 3, 0, 0, 0, 0], [0, 0, 3, 0, 0, 0], [1, 0, 4, 2, 0, 6],
    [0, 0, 0, 3, 0, 0], [0, 0, 6, 0, 0, 0], [0, 8, 7, 5, 3, 0],
    [0, 0, 0, 6, 0, 0], [6, 0, 0, 0, 0, 0],
]
OBJECT_ALIASES = {"SIGN": "SIGN*", "GUARD": "GUARD*", "ANDREA": "ANDREA*"}
INITIAL_OBJECTS = {
    1: ["SIGN*"],
    2: ["ANDREA*", "SIGN*"],
    3: ["EMPTYBALL"],
    4: ["GUARD*", "EMPTYCHARGER", "SIGN*"],
    5: ["EMPTYDOLL"],
    7: ["EMPTYCAPGUN"],
    8: ["EMPTYJUMPROPE", "SIGN*"],
}


class ToylandGame(AdventureBase):
    """State machine for the TOYLAND.BAS adventure."""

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
        # toy_count corresponds to TOTAL in the BASIC program.  The original
        # GUESSNUMB/LOGIC$ values were classroom reporting only and are omitted.
        self.extra = {"toy_count": 0}

    @property
    def toy_count(self) -> int:
        return int(self.extra.get("toy_count", 0))

    @toy_count.setter
    def toy_count(self, value: int) -> None:
        self.extra["toy_count"] = int(value)

    def game_starter(self) -> None:
        print("      Welcome to the TOYLAND Adventure!\n")
        print("You have wandered into the TOYLAND factory, where Model 1 androids")
        print("do design and manufacturing work.  Model 1 androids can have memory")
        print("problems; helping one recall a word may produce useful advice.")
        print("Andrea, a discarded Model 1, is said to be especially nice.\n")
        print("Give commands as VERB then OBJECT, such as GO NORTH, READ SIGN,")
        print("GET CHARGER, CHARGE BATTERIES, DROP JUMPROPE, or REVEAL CAPGUN.")
        print("Single-letter N/S/E/W/U/D and Q are also accepted.")
        input("If you're through taking notes, press the ENTER key to begin")
        print("\nHere is a map of THE FACTORY: (You won't see it again)\n")
        print("                              ************")
        print("You start in the ENTRY WAY->  *  ENTRY   *")
        print("                              *   WAY    *")
        print("                              ************")
        print("                                   :")
        print("               ************   ************   ************")
        print("               *  JUNK    *<->*  UPPER   *<->*  GUARD   *")
        print("               *  HEAP    *   *   HALL   *   *  ROOM    *")
        print("               ************  /************   ************")
        print("                            /")
        print("************   ************   ************")
        print("* DESIGN    *<->*  LOWER   *<->* STORAGE  *")
        print("*  ROOM     *   *   HALL   *   *   ROOM   *")
        print("************   ************   ************")
        print("                    :")
        print("               ************")
        print("               *  MEETING *")
        print("               *   ROOM   *")
        print("               ************")
        input("Push the ENTER key to continue: ")

    def describe_events(self) -> bool:
        if self.room == 4 and self.flags[13] == 0:
            print("The GUARD* is pointing to a SIGN*.  Perhaps we should READ SIGN")
            self.flags[13] = 1
        if self.room == 2 and self.flags[3] == 0:
            print("There is a forlorn-looking android here.  Her nametag reads")
            print("'ANDREA - Model 1'.  A sticker says 'not mobile - low batteries - JUNK'.")
            print("There is a message on her screen; perhaps I should READ SCREEN.")
            self.flags[3] = 1
        return False

    def evaluate(self, verb: str, obj: str) -> None:
        if self.common_command(verb, obj):
            return
        if verb in {"GO", "MOVE", "N", "S", "E", "W", "U", "D"}:
            self.move(verb, obj)
            return
        if verb in {"GET", "TAKE", "PLUCK", "EXTRACT", "PULL"}:
            if obj in {"TOY", "TOYS"}:
                print("Be more specific, e.g., GET DOLL")
            else:
                self.standard_get(obj)
            return
        if verb in {"PUT", "DROP", "GIVE"}:
            if self.room != 4:
                print("Drop them in the GUARD ROOM.")
                return
            if obj in {"TOY", "TOYS"}:
                print("DROP one specific TOY at a time e.g., DROP DOLL")
                return
            idx = self.carry_index(obj)
            if idx is None:
                print(f"You don't have the {obj}")
                return
            self.toy_count += 1
            if self.toy_count == 4:
                self.set_object(4, 1, "CHARGER")
                print("You can now take the charger to Andrea and CHARGE BATTERIES")
            self.standard_drop(obj)
            return
        if verb == "BORROW":
            print("Try  GET CHARGER")
            return
        if verb == "READ":
            if self.room == 1:
                print("It says: you may only leave if accompanied by an android. No exceptions!")
            elif self.room == 2 and self.flags[2] == 0:
                print("It says: I'm thinking of a four-letter word that has something to do with BOY.")
                print("Type GUESS followed by a four-letter word.  No answer letter is repeated.")
            elif self.room == 2:
                print("It says:  BALL  DOLL CAPGUN  JUMPROPE")
            elif self.room == 8:
                print("It says: If you should GO to the LOWER HALL and REVEAL PUPPET")
                print("then the DESIGN ROOM is somewhere west of the STORAGE ROOM")
            elif self.room == 4:
                print("It says: if you want to borrow the battery charger, bring")
                print("4 toys here and DROP them one at a time.")
            else:
                print("You are in the wrong room for that.")
            return
        if verb == "USE":
            print("Try   CHARGE BATTERIES")
            return
        if verb == "GUESS":
            if self.room != 2:
                print("Andrea says that this isn't the place for that.")
            elif self.flags[2] == 1:
                print("Andrea says that you're done with this one.")
            elif len(obj) != 4:
                print("Andrea says that she's thinking of a 4-letter word. Try again.")
            elif obj == "GIRL":
                self.flags[2] = 1
                print("Andrea says to GO to the UPPER HALL and REVEAL BALL")
                print("then GO to the DESIGN ROOM and REVEAL DOLL,")
                print("then GO to the STORAGE ROOM and REVEAL CAPGUN,")
                print("then GO to the MEETING ROOM and REVEAL JUMPROPE")
            else:
                # Preserve the game's unusual rule: count guess letters that occur
                # anywhere in GIRL, not necessarily in the same position.
                hits = sum(1 for ch in obj if ch in "GIRL")
                print(f"Andrea says that {hits} letter(s) of your")
                print("word are also found in her word.  Try again.")
            return
        if verb == "REVEAL":
            reveals = {(3, "BALL"): "BALL", (5, "DOLL"): "DOLL",
                       (7, "CAPGUN"): "CAPGUN", (8, "JUMPROPE"): "JUMPROPE"}
            item = reveals.get((self.room, obj))
            if item:
                self.set_object(self.room, 0, item)
                print("Voila!")
            elif obj == "PUPPET":
                print("Andrea fears you've fallen for an AFFIRMING THE")
                print("CONSEQUENT fallacy.  Check your text.")
            else:
                print("Nothing happened.  Are we in the right spot?")
            return
        if verb == "CHARGE":
            if self.room != 2:
                print("Take the CHARGER to Andrea")
            elif self.carry_index("CHARGER") is None:
                print("You don't have the CHARGER.  Try GET CHARGER")
            else:
                print("Andrea leaps up with renewed energy!")
                self.game_state = 1
            return
        print("I don't know that VERB")

    def closing(self) -> None:
        if self.game_state == 1:
            print("\nYou and your charged up new pal, Andrea, walk calmly")
            print("out of the toy factory, winning the game!\n")
            print("You have escaped from TOYLAND!  What a relief!\n")
            print("            HOORAY FOR YOU!!!!")
            print(" *****   WOW!!  IS THIS EXCITING OR WHAT??  ****")
        else:
            print("\nThis game is over.")


def main() -> None:
    ToylandGame().run()

if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
