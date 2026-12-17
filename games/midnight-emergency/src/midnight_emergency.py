#!/usr/bin/env python3
"""Midnight Emergency by John H Doolittle — Python 3 port.

The supplied file is MIDNIGHT.BAS, while its internal Turbo BASIC title and
DOS-era messages call the game TOWNHOUSE / THE TOWNHOUSE ADVENTURE.  The Python
project uses the supplied catalog title "Midnight Emergency" and documents the
historical internal name without altering the archived BASIC source.

Original author: John H. Doolittle.  The supplied description dates the game to
circa 1990, updated through 1996, with source released in 2023.

The port preserves the 13-room house, chores and clue chain, five-item
inventory, two-word parser, locked pantry/attic/closet sequence, and 300-turn
limit.  Classroom/session reporting (LOGON, REPORT.DTA, TOWNDATA.TXT,
name-number, command history, timing/statistics) is intentionally absent.

Python port version: 1.0.1 (2026). Standard-library only.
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
# Principal BASIC flags: 1 game state; 2 dishes washed; 3 pantry unlocked;
# 4 hall mopped; 5 clothes washed; 6 lights on; 7 phone answered; 8 sink
# cleaned; 9 attic unlocked; 11 dirty clothes picked up.
PROGRAM_TITLE = "Midnight Emergency by John H Doolittle"
VERSION = "1.0.1"
SAVE_FILENAME = "midnight_emergency_by_john_h_doolittle_save.json"
ROOM_NAMES = ["", "PANTRY", "BOTTOM OF THE STAIRWELL", "KITCHEN", "LOWER HALL",
              "LIBRARY", "LIVING ROOM", "CLOSET", "ATTIC", "MASTER BEDROOM",
              "UPPER HALL", "BATHROOM", "TOP OF THE STAIRWELL", "SMALL BEDROOM"]
MOVEMENT = [[0,0,0,0,0,0],
 [0,3,0,0,0,0], [0,4,0,0,12,0], [1,5,4,0,0,0], [2,6,0,3,0,0],
 [3,0,6,0,0,0], [4,0,0,5,0,0], [0,0,0,0,0,0], [0,10,0,0,0,0],
 [7,11,10,0,0,0], [8,12,13,9,0,0], [9,0,0,0,0,0], [10,0,0,0,0,2],
 [0,0,0,10,0,0]]
OBJECT_ALIASES = {
 "SIGN":"SIGN*", "DISHES":"DISHES*", "TELEPHONE":"TELEPHONE*", "MOP":"DUSTMOP",
 "PHONE":"TELEPHONE*", "PIN":"HAIRPIN", "HAIR":"HAIRPIN", "CLOTHES":"DIRTY-CLOTHES",
 "DIRTY":"DIRTY-CLOTHES", "WASHER":"WASHER-DRYER*", "DRYER":"WASHER-DRYER*",
 "MACHINE":"WASHER-DRYER*", "CAN":"LATCHFREE", "LATCH":"LATCHFREE", "SPRAY":"LATCHFREE",
 "SINK":"SINK*", "COUCH":"COUCH*",
}
INITIAL_OBJECTS = {
 1:["WASHER-DRYER*", "EMPTYCLEAN-CLOTHES*"],
 3:["DUSTMOP", "EMPTYKEY", "SINK*"], 4:["DUST", "EMPTYNOTE"],
 5:["SIGN*", "TELEPHONE*"], 6:["COUCH*"], 8:["EMPTYLATCHFREE"],
 9:["DIRTY-CLOTHES"], 11:["SINK*", "EMPTYHAIRPIN"],
}


class MidnightEmergencyGame(AdventureBase):
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME
    room_names=ROOM_NAMES; movement=MOVEMENT; object_aliases=OBJECT_ALIASES
    initial_objects=INITIAL_OBJECTS; start_room=6; load_is_restore=True

    def game_starter(self) -> None:
        print("          WELCOME TO THE TOWNHOUSE ADVENTURE!\n")
        print("Mr. and Mrs. Graham have gone to a movie and left you babysitting Anna.")
        print("You fell asleep on the living-room couch and dreamed they returned to find")
        print("Anna missing.  You awaken in a cold sweat.  Everything seems fine -- but is it?\n")
        print("Use VERB OBJECT commands such as GO NORTH, READ SIGN, ANSWER PHONE,")
        print("WASH DISHES, MOP FLOOR, PICK LOCK, and SPRAY LATCHFREE.")
        input("If you're through taking notes, press the ENTER key to begin")

    def describe_events(self) -> bool:
        if self.flags[5] == 1 and self.flags[7] == 0:
            print("The phone is ringing.  ANSWER it!")
        if self.room == 3 and self.flags[2] == 0:
            print("The sink is full of dirty dishes.")
        if self.room == 4 and self.flags[4] == 0:
            print("The floor is covered with dust.")
        if self.room == 9 and self.flags[11] == 0:
            print("The floor is littered with dirty clothes.")
            self.flags[11] = 1
        if self.room == 11 and self.flags[8] == 0:
            print("The sink is filthy and you should CLEAN SINK")
        return False

    def evaluate(self, verb: str, obj: str) -> None:
        if self.common_command(verb,obj): return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}:
            word=verb if len(verb)==1 else obj; d=DIRECTION_INDEX.get(word)
            if d is None: print("You can't go that way"); return
            if self.room==3 and d==0 and self.flags[3]==0:
                print("Can't enter pantry -- door locked."); return
            if self.room==2 and d==4 and self.flags[6]==0:
                print("Can't climb stairs -- Too dark!"); return
            if self.room==9 and d==0 and self.game_state==0:
                print("Can't enter closet -- SPRAY latch with LATCHFREE"); return
            if self.room==10 and d==0 and self.flags[9]==0:
                print("Can't enter attic -- Door locked!"); return
            dest=self.movement[self.room][d]
            if dest==0: print("You can't go that way")
            else: self.room=dest
            return
        if verb in {"GET","TAKE","PLUCK","EXTRACT","PULL"}:
            if self.room==4 and obj=="DUST": print("Try- MOP FLOOR")
            else: self.standard_get(obj)
            return
        if verb in {"PUT","DROP","GIVE"}: self.standard_drop(obj); return
        if verb=="READ":
            if obj=="NOTE":
                if self.carry_index("NOTE") is None: print("GET the NOTE first.")
                else: print("It says- CLAP HANDS to turn on the lights.")
            elif obj=="SIGN*": print("It says - incoming calls only.")
            else: print("Try  READ SIGN*  OR  READ NOTE")
            return
        if verb in {"OIL","LUBRICATE","GREASE","SPRAY"}:
            if self.carry_index("LATCHFREE") is None: print("You don't have the LATCHFREE")
            elif self.room==9:
                print("The latch and door open easily."); self.game_state=1
            else: print("Not here")
            return
        if verb in {"DRINK","EAT"}: print("This is not the time to worry about your stomach"); return
        if verb=="UNLOCK":
            if self.room==10: print("Try- PICK LOCK.")
            elif self.carry_index("KEY") is None: print("You'll need a key.")
            elif self.room==3 and self.flags[3]==0:
                self.flags[3]=1; self.inventory[self.carry_index("KEY") or 0]="EMPTY"; print("The pantry door is open!")
            else: print("No lock here")
            return
        if verb=="PICK":
            if self.room==3: print("Try- UNLOCK DOOR")
            elif self.carry_index("HAIRPIN") is None: print("GET the HAIRPIN")
            elif self.room==10 and self.flags[9]==0: self.flags[9]=1; print("The attic door is now open!")
            else: print("This is the wrong place.")
            return
        if verb in {"MOP","DUSTMOP","DUST","SWEEP"}:
            if self.carry_index("DUSTMOP") is None: print("GET the DUSTMOP")
            elif self.room!=4: print("Not here.")
            elif self.flags[4]==0:
                self.flags[4]=1; self.set_object(4,1,"NOTE"); self.set_object(4,0,"EMPTY")
                print("You see a NOTE on the newly cleaned floor!")
            else: print("That didn't help.")
            return
        if verb=="CLEAN":
            if self.room==3: print("Try- WASH DISHES")
            elif self.room==11 and self.flags[8]==0:
                self.flags[8]=1; self.set_object(11,1,"HAIRPIN"); print("The sink is now clean -- You see something!")
            else: print("That didn't help.")
            return
        if verb=="WASH":
            if obj=="DISHES*" and self.room==3 and self.flags[2]==0:
                self.flags[2]=1; self.set_object(3,1,"KEY"); print("Under the now clean dishes you see something!"); return
            idx=self.carry_index("DIRTY-CLOTHES")
            if obj=="DIRTY-CLOTHES" and idx is None: print("GET the CLOTHES first."); return
            if obj=="DIRTY-CLOTHES" and self.room==1 and self.flags[5]==0:
                self.flags[5]=1; self.set_object(1,1,"CLEAN-CLOTHES*"); self.inventory[idx]="EMPTY"
                print("That was painless."); return
            print("Try-  CLEAN SINK"); return
        if verb=="CLAP": self.flags[6]=1; print("The lights on the stairs just went on!"); return
        if verb in {"SNEEZE","SNEZE"}:
            if self.room!=8: print("Go to the attic.")
            elif self.flags[10]==0:
                self.flags[10]=1; self.set_object(8,0,"LATCHFREE"); print("Dust clears, revealing a can of LATCHFREE spray.")
            else: print("That's nothing to sneeze at.")
            return
        if verb=="FLIP": print("HEADS!..... You lose."); return
        if verb=="BREAK": print("Temper......Temper..."); return
        if verb=="CLIMB": print("Try-  GO UP"); return
        if verb=="STICK": print("Try-    PICK LOCK"); return
        if verb=="JUMP": print("Come back down to earth!"); return
        if verb in {"PHONE","TELEPHONE"}: print("Try-   READ SIGN"); return
        if verb=="ANSWER":
            if self.flags[7]==0 and self.flags[5]==1 and self.room==5:
                self.flags[7]=1; print("A voice says -- Go to attic and  SNEEZE LOUDLY")
            else: print("Not now or not here")
            return
        if verb=="CALL": print("That didn't work ... Try something else."); return
        if verb=="USE": print("Try-   MOP FLOOR" if self.room==4 else "Try something more specific, like PICK LOCK"); return
        if verb=="DO": print("Try-  WASH DISHES"); return
        if verb in {"SIT","REST","LIE"}: print("This is no time for rest -- The game is afoot!"); return
        print("I don't know that verb")

    def closing(self) -> None:
        if self.game_state==1:
            print("\nYou enter the closet to find Anna fast asleep and completely unharmed!")
            print("Anna's parents come home and marvel at the clean house.  They give")
            print("you an extra $10 and nominate you as babysitter of the year!\n")
            print(" *****   HOORAY FOR YOU!!  YOU'VE WON THE GAME!!  ****")
        else: print("\nThis game is over.")


def main(): MidnightEmergencyGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
