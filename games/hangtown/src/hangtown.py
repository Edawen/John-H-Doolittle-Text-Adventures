#!/usr/bin/env python3
"""Hangtown by John H Doolittle — Python 3 port.

Original author: John H. Doolittle. Supplied history: written circa 1989,
updated through 1996, source released in 2023.

The port preserves the 33-room old-west adventure, treasure scoring, snake,
well, tea, animal-aid, jail, safe, boulder/map, mine and range puzzles, the
five-item inventory, two-word parser, and 300-turn limit. The original
classroom reporting/session-log code is deliberately removed.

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
# Principal BASIC flags track the dog, snake, tea, cow, jail, lantern, kitten,
# thorn, water/milk containers, bucket rope, safe, buried key/diamonds and
# seven-treasure score chain.  ``extra["dangerous"]`` models dark-mine risk.
PROGRAM_TITLE="Hangtown by John H Doolittle"; VERSION="1.0.1"; SAVE_FILENAME="hangtown_by_john_h_doolittle_save.json"
ROOM_NAMES=["","LEDGE just inside WELL*","RATTLESNAKE WELLS","HANGTOWN SQUARE","SCAFFOLD","SANDY DESERT","LAST CHANCE SALOON","STREET","HARDROCK JAIL","STEEP'S TEA ROOM","STREET","GOLDEN WELL* HOTEL","DOCTOR'S OFFICE","STREET","LIVERY STABLE","PASTURE","STREET","LIMPING HORSE CORRAL","MINER'S SHACK","STREET","FIELD","TOP OF BOULDER","CELLAR","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","MINESHAFT","RANGE"]
ROOM_TEXT=[("","") for _ in ROOM_NAMES]
for n,a,b in [
(2,"Your blood chills with fear at the sight of the huge and horrible","RATTLESNAKE guarding the WELL.  You know that one of you must die!"),
(3,"Curiously, you find yourself in the TOWN SQUARE of a dry, dusty,","apparently deserted gold rush town."),
(4,"You stand at the top of a gruesome SCAFFOLD.  The hangperson","left his/her well-worn noose here."),
(5,"The DESERT seems to stretch out forever to the EAST.","It's hard to walk in the soft sand."),
(6,"As you enter the aroma that greets you isn't the stale smoke and","whiskey smell you expected.  You feel magic in the air here."),
(7,"From the STREET you can see the town JAIL to the EAST.","You wonder why the JAIL door was left locked."),
(9,"An elegantly-dressed but crabby-looking ENGLISHMAN looks at you as","you enter the TEA ROOM, then turns away.  He needs a nice CUP of TEA."),
(10,"All you can see to the SOUTH are hoof prints and wagon ruts,","frozen forever in the hard-baked dirt of the town STREET."),
(11,"The curiously named HOTEL looks pretty run down.","Hopefully, you won't have to spend the night here."),
(12,"You can almost hear the elevator music in the DOCTOR'S OFFICE.","You see all of the earliest issues of INVESTMENT MAGAZINE."),
(13,"The ROCK you see in the STREET could do a lot of damage if","thrown accurately."),
(14,"With HAY on the floor, the LIVERY STABLE looks more comfortable","than the HOTEL. There is a small milk-pail here, but no COW."),
(15,"Here in the PASTURE is the most pathetic COW you've ever seen.","GET her some food before it's too late!"),
(17,"Here in the LIMPING HORSE CORRAL you see some SUGAR cubes that","are still in good condition. Horses love 'em."),
(20,"Here in the FIELD is a huge BOULDER with sheer walls. To","CLIMB it, You'll need something to stand upon.")]: ROOM_TEXT[n]=(a,b)
MOVEMENT=[[0,0,0,0,0,0],[0,0,0,0,2,0],[0,0,3,0,0,0],[0,7,5,2,4,0],[0,0,0,0,0,3],[0,0,5,3,0,0],[0,0,7,0,0,0],[3,10,8,6,0,0],[0,0,0,7,0,0],[0,0,10,0,0,0],[7,13,11,9,0,0],[0,0,0,10,0,0],[0,0,13,0,0,0],[10,16,14,12,0,0],[0,0,0,13,0,0],[0,0,16,0,0,0],[13,19,17,15,0,0],[0,0,0,16,0,0],[0,0,19,0,0,0],[16,33,20,18,0,0],[0,0,0,19,0,0],[0,0,0,0,0,20],[0,0,0,0,18,25],[0,27,24,0,0,0],[0,28,25,23,0,0],[0,29,26,24,22,0],[0,30,0,25,0,0],[23,31,28,0,0,0],[24,0,28,27,0,0],[25,32,30,28,0,0],[26,0,0,29,0,0],[27,0,0,0,0,0],[29,0,0,0,0,0],[19,0,0,0,0,0]]
OBJECT_ALIASES={"GOLD":"GOLD!","WELL":"WELL*","SIGN":"SIGN*","DOOR":"DOOR*","STOVE":"STOVE*","EMERALD":"EMERALD!","RUBY":"RUBY!","DIAMONDS":"DIAMONDS!","COW":"COW*","CELLAR":"CELLAR*","BOULDER":"BOULDER*","JADE":"JADE!","SILVER":"SILVER!","TURQUOISE":"TURQUOISE!","MINERAL":"MINERAL-OIL","OIL":"MINERAL-OIL","SAFE":"SAFE*","MIRROR":"MIRROR*"}
INITIAL_OBJECTS={1:["GOLD!"],2:["WELL*","SNAKE","BUCKET"],3:["SIGN*"],4:["ROPE"],5:["EMPTYKEY"],6:["KETTLE","SIGN*","EMPTYMIRROR*","EMPTYSILVER!"],7:["DOOR*"],8:["CUP"],9:["STOVE*","SIGN*","EMPTYEMERALD!","CHAIR"],10:["EMPTYRUBY!"],11:["SAFE*","EMPTYJADE!","MATCHES"],12:["MAGAZINES","TWEEZERS","MINERAL-OIL"],13:["ROCK"],14:["SHOVEL","HAY","PAIL"],15:["COW*"],17:["SUGAR"],18:["TEA","CELLAR*"],20:["BOULDER*"],21:["MAP"],22:["LANTERN"],31:["EMPTYDIAMONDS!"],33:["EMPTYTURQUOISE!"]}

class HangtownGame(AdventureBase):
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME; room_names=ROOM_NAMES; room_text=ROOM_TEXT
    movement=MOVEMENT; object_aliases=OBJECT_ALIASES; initial_objects=INITIAL_OBJECTS; start_room=3; load_is_restore=True
    def reset_game_state(self): self.extra={"dangerous":1}
    def game_starter(self):
        print("                WELCOME TO HANGTOWN\n")
        print("Come away with me on an exciting adventure to HANGTOWN, home of the GOLD rush!")
        print("Cope with mad dogs and ENGLISHMEN! Save endangered animals! GET TREASURES! MAKE TEA!")
        print("Give commands as VERB OBJECT; N/S/E/W/U/D are movement shortcuts.")
        input("Press ENTER to begin")
    def describe_events(self):
        if self.room==22 and self.flags[20]==0: print("The glowing LANTERN is quite bright"); self.flags[20]=1
        if self.room==10 and self.flags[4]==1 and self.flags[8]==0: print("There is a shy and hungry KITTEN here")
        if self.room==9 and self.flags[4]==0: print("There is an unhappy ENGLISHMAN* here")
        if self.room==33 and self.flags[4]==1 and self.flags[9]==0:
            if self.present_index("SUGAR") is None: print("You see a limping HORSE. You'll need a bribe to lure him over.")
            else: print("The HORSE with a THORN in his hoof is nibbling on the SUGAR")
        if 23<=self.room<=32 and self.carry_index("LANTERN") is None:
            print("Too dark -- Dangerous!"); self.extra["dangerous"]=int(self.extra.get("dangerous",1))+1
            if self.extra["dangerous"]>=8: print("You bumped your head in the dark"); self.game_state=-1
        if self.room==15: print("There is a contented COW here" if self.flags[5] else "There's a mighty hungry COW here")
        if self.room==18 and self.flags[2]==0:
            if self.carry_index("SNAKE") is None:
                print("A vicious DOG chases you out of the shack and back into the STREET"); self.room=19; return True
            self.flags[2]=1; print("The DOG was frightened off by the dead RATTLESNAKE")
        if self.flags[21]==0 and self.turn_number>90 and self.flags[2]==0 and self.present_index("SNAKE") is not None:
            self.flags[21]=1; print("A coyote strolls by, sees the dead SNAKE and runs away")
        if self.flags[24]==0 and self.flags[21]==1 and self.room_names[self.room]=="STREET" and self.turn_number>120:
            self.flags[24]=1; print("A tourist tells you his dog ran off after seeing a dead SNAKE.")
        if self.turn_number==150 and self.flags[17]==0 and self.flags[26]==0:
            self.flags[26]=1; print("The JAIL door KEY is buried somewhere.")
        return False
    def evaluate(self,verb,obj):
        if self.common_command(verb,obj): return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}:
            if obj=="WELL*":
                if self.room!=2: print("Not here")
                elif self.flags[3]==0: print("SNAKE won't let me")
                else: print("OK"); self.room=1
                return
            if obj=="CELLAR*" and self.room==18: print("OK"); self.room=22; return
            word=verb if len(verb)==1 else obj
            if self.room==7 and self.flags[6]==0 and word in {"E","EAST"}: print("Can't enter JAIL - door is locked"); return
            self.move(verb,obj); return
        if verb in {"GET","TAKE","PLUCK","EXTRACT","PULL","REMOVE"}:
            if obj=="WATER":
                if self.room==1: print("Too dangerous from the LEDGE"); return
                if self.room!=2: print("I don't see WATER"); return
                if self.flags[3]==0: print("The SNAKE won't let me"); return
                if self.carry_index("BUCKET") is None: print("You'll need a BUCKET."); return
                if self.flags[12]==0: print("The BUCKET won't reach the WATER."); return
                self.flags[11]=1; print("OK"); return
            if obj=="MILK":
                if self.room!=15: print("Find a COW"); return
                if self.flags[5]==0: print("The hungry COW is too nervous"); return
                if self.carry_index("PAIL") is None: print("You'll need a PAIL"); return
                self.flags[23]=1; print("OK"); return
            if obj=="THORN":
                if self.carry_index("TWEEZERS") is None: print("You'll need something to remove the THORN with."); return
                if self.room==33 and self.flags[4]==1 and self.flags[9]==0 and self.present_index("SUGAR") is not None:
                    print("The happy HORSE shakes something from its mane and runs away"); self.set_object(33,0,"TURQUOISE!"); self.flags[9]=1
                else: print("I don't see THORN")
                return
            if self.room==10 and obj=="KITTEN": print("Too shy - Runs away from you"); return
            if obj=="SNAKE" and self.flags[3]==0: print("I don't handle live SNAKES, thank you very much"); return
            self.standard_get(obj); return
        if verb in {"PUT","DROP","GIVE"}:
            if obj=="MILK": print("Try DROP PAIL"); return
            if obj=="PAIL" and self.room==10 and self.flags[8]==0 and self.carry_index("PAIL") is not None:
                self.flags[8]=1; self.set_object(10,0,"RUBY!")
                print("The now full KITTEN returns with a pack rat. The pack rat drops something and runs off."); return
            if obj=="WATER": print("Try FILL KETTLE"); return
            if obj=="HAY" and self.room==15 and self.carry_index("HAY") is not None: self.flags[5]=1
            self.standard_drop(obj); return
        if verb in {"LOOK","EXAMINE","INSPECT"}:
            if self.room==2 and obj=="WELL*": print("I see GOLD! Maybe I should GO WELL*")
            elif self.room==6 and obj=="MIRROR*": print("ITEM #2: Sometimes I'm perky, Sometimes I'm a drip; When I'm freshly brewed, Would you like a sip?")
            elif obj=="SIGN*": print("Try READ SIGN*")
            elif obj=="MAP": print("Try READ MAP")
            else: print("I don't see anything unexpected")
            return
        if verb=="READ":
            if self.room==9 and obj=="SIGN*": print("To MAKE TEA -- DROP TEA, KETTLE, PAIL of MILK, SUGAR, MATCHES, CUP, MAGAZINES here, then MAKE TEA")
            elif self.room==3 and obj=="SIGN*": print("DROP TREASURES! Such as GOLD! here and type SCORE")
            elif self.room==6 and obj=="SIGN*": print("Some things you need can be found here. ITEM #1: I hang on the wall; when you LOOK at me, you see only you.")
            elif obj=="MAP" and self.carry_index("MAP") is not None: print("Says DOWN WEST WEST SOUTH SOUTH DIG")
            else: print("Try READ SIGN* or READ MAP")
            return
        if verb in {"OIL","LUBRICATE","GREASE"}:
            if self.carry_index("MINERAL-OIL") is None: print("You don't have the MINERAL-OIL")
            elif self.room==11: self.flags[13]=1; print("OK")
            else: print("Not here")
            return
        if verb in {"DRINK","EAT"}: print("What is it with you and food?"); return
        if verb=="SCORE":
            if self.room!=3: print("Return to the TOWN SQUARE"); return
            score=2+14*sum(1 for x in self.room_objects[3][:10] if x.endswith("!")); print(f"Your SCORE is {score}")
            if score==100: print("You win!!!! Fantastic Job!!! YAHOO!!"); self.game_state=1
            else: print(f"{100-score} points to go")
            return
        if verb=="CLIMB":
            if obj=="WELL*": print("Try GO WELL*"); return
            if self.room==20:
                if self.present_index("CHAIR") is None:
                    if self.carry_index("CHAIR") is not None: print("PUT or DROP CHAIR here first.")
                    else: print("The BOULDER is too high, GET something to stand on")
                else: print("Good climbing!"); self.room=21
            else: print("Come down from there!")
            return
        if verb in {"TIE","CONNECT","ATTACH"}:
            if self.carry_index("ROPE") is None: print("You'll need the ROPE")
            elif self.carry_index("BUCKET") is None: print("GET the BUCKET")
            elif obj in {"ROPE","BUCKET"}: self.flags[12]=1; print("One end of the rope is tied to the BUCKET")
            else: print("I hardly know you!")
            return
        if verb in {"UNTIE","UNDO"}:
            if self.flags[12] and obj in {"ROPE","BUCKET"}: self.flags[12]=0; print("OK")
            return
        if verb=="LOWER": print("Try GET WATER"); return
        if verb=="MILK": print("Try GET MILK"); return
        if verb=="KILL":
            if self.room==2 and self.flags[3]==0:
                if self.carry_index("ROCK") is None: print("You'll need a suitable weapon")
                else: print("The dead RATTLESNAKE is still frightening."); self.flags[3]=1
            else: print("You must think I'm crazy!")
            return
        if verb=="UNLOCK":
            if obj=="SAFE*": print("Try OPEN SAFE"); return
            if self.carry_index("KEY") is None: print("You'll need a KEY"); return
            if self.room==7: self.flags[6]=1; print("The JAIL DOOR* is unlocked. You can GO EAST")
            else: print("No lock here")
            return
        if verb=="OPEN":
            if self.room==11 and obj=="SAFE*":
                if self.flags[13]==0: print("The rusty hinge needs OIL to open")
                elif self.flags[15]==0: self.set_object(11,1,"JADE!"); self.flags[15]=1; print("I see JADE!")
                else: print("It is open!")
            elif obj=="DOOR*" and self.flags[6]==0: print("The JAIL DOOR is locked!")
            elif self.room==7 and obj=="DOOR*": print("The JAIL DOOR is open, GO EAST to enter")
            else: print("No........You can't make me")
            return
        if verb=="THROW": print("Try KILL SNAKE" if self.room==2 else "Not here"); return
        if verb in {"DIG","SHOVEL"}:
            if self.carry_index("SHOVEL") is None: print("You'll need a SHOVEL"); return
            if self.room==31 and self.flags[16]==0: self.set_object(31,0,"DIAMONDS!"); self.flags[16]=1; print("I hit something"); return
            if self.room==5 and self.flags[17]==0: self.set_object(5,0,"KEY"); self.flags[17]=1; print("I hit something"); return
            print("The substrate is too hard here to dig"); return
        if verb in {"MAKE","PREPARE"}:
            if obj!="TEA": print("Don't know how"); return
            checks=[("TEA","You'll need TEA"),("KETTLE","You'll need a KETTLE FILLed with WATER."),("PAIL","You'll need a PAIL FILLed with MILK."),("SUGAR","You'll need the SUGAR"),("MATCHES","You'll need some MATCHES"),("CUP","You'll need a CUP"),("MAGAZINES","You'll need something to burn")]
            for item,msg in checks:
                if self.present_index(item) is None: print(msg); return
            if not self.flags[10]: print("You'll need a KETTLE FILLed with WATER."); return
            if not self.flags[23]: print("You'll need a PAIL FILLed with MILK."); return
            if self.flags[18]==0: self.flags[4]=1; self.flags[18]=1; self.set_object(9,2,"EMERALD!"); print("The grateful ENGLISHMAN leaves a big tip")
            else: print("Not again!")
            return
        if verb=="FILL":
            if obj=="KETTLE" and (self.carry_index("KETTLE") is not None or self.present_index("KETTLE") is not None) and self.flags[11]: self.flags[10]=1; print("The KETTLE is FILLed.")
            elif obj=="BUCKET" and self.room==2: print("Try GET WATER")
            elif obj=="PAIL" and self.room==15: print("Try GET MILK")
            else: print("You'll need a KETTLE or a BUCKET or a PAIL")
            return
        if verb=="ENTER": print("Try GO WELL* or GO CELLAR*"); return
        if verb=="BURN": print("Too green --- Won't BURN." if obj=="HAY" else "Don't play with fire!"); return
        if verb in {"MIRROR","MIRROR*"}: self.set_object(6,2,"MIRROR*"); print("Suddenly you notice a MIRROR* on the wall opposite the SIGN*"); return
        if verb=="SAY": print("Just type the word you were going to say"); return
        if verb=="COFFEE":
            if self.flags[22]==0: self.flags[22]=1; self.set_object(6,3,"SILVER!"); print("A passing prospector takes the fresh coffee, leaving some SILVER! in exchange.")
            else: print("All that's left of the coffee is the aroma")
            return
        if verb=="FEED": print("Try the word GIVE followed by the name of the food."); return
        if verb=="USE": print("Try - DIG or UNLOCK or TIE or PLUCK"); return
        if verb=="REVEAL": print("Just type the name of the object by itself."); return
        print("I don't know that verb")
    def closing(self): print("\n ***** HOORAY FOR YOU!! YOU'VE WON HANGTOWN!! *****" if self.game_state==1 else "\nThis game is over.")
def main(): HangtownGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
