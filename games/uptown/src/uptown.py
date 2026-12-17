#!/usr/bin/env python3
"""Uptown by John H Doolittle — Python 3 port.

Original author: John H. Doolittle.  The supplied description dates the game to
circa 1990, updated through 1996, with source released in 2023.

This port preserves the 16-room Braenover Hall investigation, Andrea's three
word-recall puzzles, four evidence items, room notes, dog/cat sequence, safe,
car/flashlight/attic chain, final three-letter accusation, two-word parser,
five-item inventory, and 300-turn session limit.

The original source includes classroom/session analysis through LOGON,
REPORT.DTA and UPDATA.TXT plus guess/safe/final-answer counters and LOGIC$
fallacy logging. Those reporting facilities are intentionally absent from the
active Python game because their external data/schema was not supplied.

SOURCE CORRECTION: Turbo BASIC has CASE ",DRINK","IMBIBE".  The accidental
leading comma makes normal DRINK unreachable; this port accepts DRINK and
IMBIBE, as was done for Boardwalk.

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
# The original uses room-number flags for Andrea's three word puzzles plus
# flags for the cat/dog, plant/safe, yarn, car/flashlight, attic, evidence
# notes and final accusation.  Only puzzle state is retained; classroom
# GUESSNUMB/TRYNUMB/SLAMMER/LOGIC$ reporting counters are not.
PROGRAM_TITLE="Uptown by John H Doolittle"; VERSION="1.0.1"
SAVE_FILENAME="uptown_by_john_h_doolittle_save.json"
ROOM_NAMES=["","BACKYARD","GARAGE","TOOL ROOM","LOWER LANDING","BATHROOM","DINING ROOM","KITCHEN","HALL","ENTRYWAY","LIBRARY","OFFICE","UPPER LANDING","BLUE BEDROOM","PINK BEDROOM","BEIGE BEDROOM","ATTIC"]
ROOM_TEXT=[("", ""),
("We're outside of the house in the backyard.  The dirt","shows the signs of much digging and smoothing over."),
("Here in the garage is a vintage classic car.  Andrea","is admiring the paint job."),
("Funny, you don't notice any tools here in the tool room.","This is a weird house."),
("Here on the lower landing stands a magnificent bust of","Wolfgang Amadeus Mozart.  Careful, it doesn't look stable."),
("The bathroom is nice ... running water ... the whole bit."," "),
("Here in the dining room, you can't help but notice that","a portable radio is bolted to a shelf.  Strange."),
("The kitchen is clearly the scene of a major","remodeling project."),
("Here in the cavernous hall, your footsteps echo on the","marble floor.  Ahead, you see a cat scamper by."),
("The entryway could have been called an atrium -- it's","that airy and light.  Andrea loves it."),
("From the dust in the library, you guess that Uncle Gus","doesn't read much."),
("The office is an office .....  What can I say?","The painting is ugly and the plant's about dead."),
("Architecturally, the upper landing is not noteworthy."," "),
("As you enter the blue bedroom, a huge dog tries to take a ","bite out of you.  Luckily, a rope ties him to the bedpost."),
("You thought you heard a motor shutting off as you ","entered the pink bedroom.  Very odd."),
("The beige bedroom is ... well ..... beige."," "),
("No surprise here.  The musty attic is dark and damp.","I'll bet the roof leaks in winter.")]
MOVEMENT=[[0,0,0,0,0,0], [0,0,2,0,0,0],[0,3,0,1,4,0],[2,0,0,0,0,0],[0,6,0,0,12,2],[0,0,6,0,0,0],[4,7,8,5,0,0],[6,0,0,0,0,0],[11,10,9,6,0,0],[0,0,0,8,0,0],[8,0,0,0,0,0],[0,8,0,0,0,0],[14,15,0,13,0,4],[0,0,12,0,0,0],[0,12,0,0,0,0],[12,0,0,0,0,0],[0,0,0,0,0,14]]
OBJECT_ALIASES={"GUN":"PISTOL","HOLES":"HOLES*","HOLE":"HOLE*","NOTE":"NOTE*","LIGHT":"FLASHLIGHT","BUST":"BUST*","RUBBLE":"RUBBLE*","SINK":"SINK*","SHELF":"SHELF*","RADIO":"RADIO*","BATTERY":"BATTERIES","SIGN":"SIGN*","PLANT":"PLANT*","PAINTING":"PAINTING*","SAFE":"SAFE*","LETTER":"LETTERS","SHARDS":"SHARD","BED":"BED*","DOG":"DOG*","BUTTON":"BUTTON*","NIGHTSTAND":"NIGHTSTAND*","LADDER":"LADDER*","CHARGE":"CHARGES","CAT":"CAT*","CAR":"CAR*"}
INITIAL_OBJECTS={1:["EMPTYPISTOL","EMPTYHOLES*","NOTE*"],2:["CAR*","EMPTYFLASHLIGHT"],3:["EMPTYWIRE"],4:["BUST*","EMPTYRING","EMPTYRUBBLE*","NOTE*"],5:["SINK*"],6:["SHELF*","RADIO*","EMPTYBATTERIES","NOTE*"],7:["SIGN*","GLASS","EMPTYKEY"],8:["NOTE*"],9:["SIGN*"],10:["NOTE*","EMPTYYARN"],11:["PLANT*","PAINTING*","EMPTYSHARD"],12:["NOTE*"],13:["BED*","DOG*","EMPTYCAT*"],14:["NOTE*","EMPTYBUTTON*","EMPTYLADDER*"],15:["EMPTYNIGHTSTAND*","EMPTYNECKLACE"],16:["NOTE*"]}

class UptownGame(AdventureBase):
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME
    room_names=ROOM_NAMES; room_text=ROOM_TEXT; movement=MOVEMENT; object_aliases=OBJECT_ALIASES; initial_objects=INITIAL_OBJECTS; start_room=9
    def reset_game_state(self): self.described=[False]*len(self.room_names)
    def game_starter(self):
        print("              WELCOME TO UPTOWN!\n")
        print("Your uncle Gus Braenover, a police inspector, is temporarily unable to work.")
        print("You and Andrea must finish three cases involving suspects Ash, Baker, and Carr:")
        print("murder, jewel theft, and blackmail. Gather the letters, murder weapon, stolen")
        print("jewels, and the logical clues in Gus's notes before you PRESS CHARGES.")
        input("If you're through taking notes, press the Enter key for more.")
        print("\nCOMMAND INSTRUCTIONS: use VERB OBJECT, e.g. READ SIGN, GET SHARD,")
        print("FILL GLASS, CUT ROPE, OPEN SAFE, PRESS CHARGES. N/S/E/W/U/D also work.")
        input("If you're through taking notes, press the Enter key to begin")
    def describe_events(self):
        words={2:("FINGER","RING"),11:("WATER","PLANTS"),15:("WIRE","ELECTRICITY")}
        if self.room in words and self.flags[self.room]==0:
            w,c=words[self.room]; print(f"Andrea says that she's thinking of a {len(w)}-letter word")
            print(f"that has something to do with {c}. Type GUESS followed by your guess.")
        if self.room==13 and self.carry_index("YARN") is not None and self.flags[12]==0:
            self.flags[12]=1; self.set_object(13,2,"CAT*")
            print("The cat came in with you and leaped atop the canopy bed as the dog lunged.")
        if self.room==4 and self.carry_index("YARN") is not None and self.flags[3]==0:
            self.flags[3]=1; print("The cat makes an unsuccessful dive for the yarn and then scampers away.")
        return False
    def message(self, room):
        if room==2:
            print("Andrea remembers that we need a ring and necklace and mentions the locked NIGHTSTAND* in the beige bedroom."); self.set_object(15,0,"NIGHTSTAND*")
        elif room==11:
            print("Andrea says we ought to water the plant, find the blackmail letters, and free the dog.")
        elif room==15:
            print("Andrea mentions the baling WIRE in the tool room and the KEY in the kitchen."); self.set_object(3,0,"WIRE"); self.set_object(7,2,"KEY")
    def evaluate(self,verb,obj):
        if self.common_command(verb,obj): return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}: self.move(verb,obj); return
        if verb in {"GET","TAKE"}:
            if obj=="BATTERIES" and self.flags[14]==0: print("Try  REMOVE BATTERIES"); return
            if obj=="NOTE*": print("Try  READ NOTE*"); return
            if obj=="SIGN*": print("Try  READ SIGN*"); return
            if obj=="WATER": print("Try  FILL GLASS"); return
            if self.flags[6]==0 and obj=="YARN" and self.room==10:
                print("A cat seems to be showing great interest in the yarn, then scampers off."); self.flags[6]=1
            self.standard_get(obj); return
        if verb in {"PUT","DROP","GIVE"}:
            if obj in {"WATER","GLASS"}: print("Try   WATER PLANT"); return
            self.standard_drop(obj); return
        if verb=="READ":
            if self.room==7: print("The sign says the kitchen is under repair; get water from the bathroom."); return
            if self.room==9: print("Gather 4 vital pieces of evidence here and 4 additional clues, then PRESS CHARGES."); return
            notes={1:(18,"If Ash is the murderer then the murderer is older than I am."),4:(0,"If Ash is the murderer then COUGH TWICE"),6:(22,"If Ash is the murderer then the office is north of the hall."),8:(19,"Ash is 5 feet 9 inches tall and the murderer is younger than I am."),10:(0,"If Carr is not the murderer then SNEEZE ONCE"),12:(23,"If the kitchen is north of the dining room then Carr is the murderer."),14:(21,"If Ash is not the murderer then Baker isn't either."),16:(20,"Either Ash is over 6 feet tall or Baker is not the jewel thief.")}
            if self.room in notes:
                flag,text=notes[self.room]; print("The inspector's note reads:"); print(text)
                if flag: self.flags[flag]=1
            else: print("Andrea says that we're in the wrong room for that.")
            return
        if verb in {"DRINK","IMBIBE"}: print("Andrea says that you are not thirsty."); return
        if verb=="GUESS":
            words={2:"FINGER",11:"WATER",15:"WIRE"}
            if self.room not in words: print("Andrea says that this isn't the place for that."); return
            word=words[self.room]
            if self.flags[self.room]==1: print("Andrea says that you're done with this one."); return
            if len(obj)!=len(word): print(f"Andrea says that she's thinking of a {len(word)}-letter word. Try again."); return
            if obj==word: self.flags[self.room]=1; self.message(self.room); return
            hits=sum(1 for ch in obj if ch in word); print(f"Andrea says that {hits} letters of your word are also found in her word. Try again."); return
        if verb=="PLAY": print("Sounds fine." if self.room==6 and obj=="RADIO*" else "Andrea warns that we have no time for such foolishness."); return
        if verb=="COUGH": print("Andrea thinks you're jumping to conclusions." if self.flags[22]==0 else "You may have fallen for an affirming the consequent fallacy. Check your text."); return
        if verb=="SNEEZE": print("You need more information to reach that conclusion." if self.flags[23]==0 else "You may have fallen for a denying the antecedent fallacy. Check your text."); return
        if verb=="WATER":
            if self.room!=11: print("Andrea reminds you that the plant is in the office."); return
            idx=self.carry_index("GLASS")
            if idx is None: print("Andrea thinks you should get the glass first."); return
            if self.flags[7]==0: print("Andrea thinks you should FILL GLASS with water first."); return
            self.set_object(11,2,"SAFE*"); self.set_object(11,4,"RUBBLE*"); self.set_object(11,5,"SHARD"); self.inventory[idx]="EMPTY"
            print("The glass breaks while watering the plant. The revived plant tips the painting, revealing a hidden wall safe; one sharp SHARD remains."); return
        if verb=="FILL":
            if obj!="GLASS": print("Andrea thinks the only thing to fill is the glass."); return
            if self.room!=5: print("This isn't the place for that."); return
            if self.carry_index("GLASS") is None: print("Get the glass first."); return
            if self.flags[7]==1: print("Already accomplished."); return
            self.flags[7]=1; print("You now have a full glass of water!"); return
        if verb=="OPEN":
            if obj in {"CAR*","CAR"}: print("Try  UNLOCK CAR*")
            elif obj=="NIGHTSTAND*": print("Didn't work. Andrea says to try to PICK LOCK")
            elif obj!="SAFE*": print("Can't.")
            else: print("The safe has a 3-dial lock, each dial 1-3. Type TRY followed by a combination, e.g. TRY 121.")
            return
        if verb=="BREAK": print("Andrea is sulking. She hates violence."); return
        if verb=="TRY":
            if self.room!=11: print("Go to the office first."); return
            if self.flags[9]==1: print("The safe is already open."); return
            if len(obj)!=3 or any(c not in "123" for c in obj): print("TRY a 3-digit number using 1, 2, or 3."); return
            if obj=="231": self.flags[9]=1; self.set_object(11,3,"LETTERS"); print("The safe opens, revealing the blackmail letters.")
            else: print(f"The safe didn't open, but Andrea heard {sum(a==b for a,b in zip(obj,'231'))} tumbler(s) fall.")
            return
        if verb=="DIG": print("Can't. Get some help."); return
        if verb=="USE": print("To do what? Be more specific."); return
        if verb in {"FREE","UNTIE"}:
            if self.room!=13: print("You are in the wrong room for that.")
            elif self.flags[5]==1: print("The dog is long gone.")
            elif self.flags[4]==1: print("For some reason, you back up when the dog growls.")
            else: self.flags[4]=1; self.set_object(10,1,"YARN"); print("Andrea noticed a piece of yarn in the library that might help.")
            return
        if verb in {"CUT","SLICE"}:
            if self.room!=13: print("Not here."); return
            if obj!="ROPE": print("Try  CUT ROPE"); return
            if self.flags[5]==1: print("The dog, as they say, has split."); return
            if self.flags[12]==0: print("Andrea pulls you back just as the dog's teeth close on your hand."); return
            if self.carry_index("SHARD") is None: print("Get something to cut with."); return
            self.flags[5]=1; self.set_object(13,2,"EMPTY"); self.set_object(13,1,"EMPTY"); self.set_object(4,0,"EMPTY"); self.set_object(4,1,"RING"); self.set_object(4,2,"RUBBLE*"); self.set_object(1,0,"PISTOL"); self.set_object(1,1,"HOLES*")
            print("The freed dog bounds out with the cat in pursuit. A crash follows; the bust falls, revealing a RING, and a PISTOL is exposed in the backyard."); return
        if verb=="UNLOCK":
            if self.room!=2: print("Try  PICK  or  OPEN"); return
            if self.flags[13]==1: print("It's been done, as they say."); return
            if self.carry_index("KEY") is None: print("Get the key first."); return
            self.flags[13]=1; self.set_object(2,1,"FLASHLIGHT"); print("The car trunk opens, revealing an empty flashlight."); return
        if verb=="PICK":
            if self.room!=15: print("Not here."); return
            if self.flags[24]==1: print("We've finished with that."); return
            if self.carry_index("WIRE") is None: print("You'll need a piece of wire."); return
            self.flags[24]=1; self.set_object(15,1,"NECKLACE"); print("You pick the nightstand lock; inside is a valuable NECKLACE."); return
        if verb=="REMOVE":
            if self.flags[14]==1: print("That's been done already."); return
            if self.room!=6: print("This is hardly the place."); return
            self.flags[14]=1; self.set_object(6,2,"BATTERIES"); print("Andrea says we can now LOAD FLASHLIGHT."); return
        if verb=="UNLOAD": print("Andrea doesn't like that idea."); return
        if verb=="LOAD":
            if obj not in {"FLASHLIGHT","BATTERIES"}: print("Andrea says you shouldn't do something you'll regret."); return
            if self.flags[16]==1: print("You're becoming repetitive."); return
            if self.carry_index("FLASHLIGHT") is None: print("Get the flashlight."); return
            if self.present_index("BATTERIES") is None: print("I don't see the batteries."); return
            self.set_object(6,2,"EMPTY"); self.flags[16]=1; self.set_object(14,1,"BUTTON*"); print("The flashlight now shines brightly. Andrea recalls a wall button in the pink bedroom."); return
        if verb in {"TURN","SWITCH"}: print("Somehow, that didn't work."); return
        if verb=="PUSH":
            if self.flags[16]==0: print("Andrea says she hates people who push or press too much."); return
            if self.room!=14: print("Not here."); return
            if self.flags[17]==1: print("Nothing else happens."); return
            self.flags[17]=1; self.set_object(14,2,"LADDER*"); print("A motor lowers a ladder from the ceiling. With a light you can CLIMB LADDER to the attic."); return
        if verb=="CLIMB":
            if self.room!=14: print("This isn't the place for that.")
            elif self.flags[17]==0: print("PUSH BUTTON first.")
            elif self.carry_index("FLASHLIGHT") is None: print("You'll need to carry the flashlight.")
            else: print("Upsy daisy."); self.room=16
            return
        if verb=="PRESS":
            if obj!="CHARGES": print("Try PRESS CHARGES or PUSH BUTTON"); return
            if self.room!=9: print("Go to the entryway first."); return
            for evidence in ("LETTERS","NECKLACE","RING","PISTOL"):
                if self.present_index(evidence) is None: print(f"DROP the {evidence} here first."); return
            if sum(self.flags[i]==1 for i in range(18,22))<4: print("You still have one or more notes to ponder."); return
            print("Enter the solution by first letter of last name: murderer, jewel thief, blackmailer.")
            try: answer=input("Enter a 3-letter answer (e.g., ABC), please. ").strip().upper()
            except EOFError: answer=""
            if answer=="CAB": self.game_state=1; print("Charges are pressed and the rascals are taken to the hoosgow.")
            elif answer.startswith("C"): print("You may have fallen for a denying the antecedent fallacy.")
            elif answer.startswith("B"): print("You may have failed to follow an affirming the antecedent syllogism.")
            elif len(answer)>1 and answer[1]=="B": print("You may have misread a disjunctive syllogism. Go over your notes.")
            else: print("The accusation does not fit the clues.")
            return
        print("Andrea says to try another verb.")
    def closing(self):
        print("\n *****   HOORAY FOR YOU!!  YOU'VE WON THE GAME!!  ****" if self.game_state==1 else "\nThis game is over.")

def main(): UptownGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
