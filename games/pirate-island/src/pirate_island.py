#!/usr/bin/env python3
"""Pirate Island by John H Doolittle — Python 3 port.

Original author: John H. Doolittle. Supplied history: written circa 1989,
updated through 1996, source released in 2023.

This port preserves the 21-room ship/island map, escape from the brig,
malaria/quinine, disguise, code/parrot, branch-to-spear, fishing, cooking,
hermit, pirate diversion and prisoner rescue puzzles, plus the original
five-item inventory, two-word parser and 300-turn limit. Classroom reporting
and session logging are deliberately removed.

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
# Principal BASIC flags track pirate clothes, spear/branch, cooked fish,
# hermit health/diversion, brig escape, quinine, revealed objects and parrot
# name.  Flag 8 is especially important: the prisoners cannot be freed until
# the hermit has drawn the pirates back to the ship.
PROGRAM_TITLE="Pirate Island by John H Doolittle"; VERSION="1.0.1"; SAVE_FILENAME="pirate_island_by_john_h_doolittle_save.json"
ROOM_NAMES=["","FOOD LOCKER","SHIP'S LAUNDRY","MAIN DECK","CODE ROOM","OPEN SEA","ARMORY","SANDY BEACH","ROCKY BEACH","TIDE POOL","UPPER BEACH","WOODS","HILLSIDE","HILLTOP","PIRATE'S FORT","HUT","CAMPFIRE AREA","STOCKADE","PASSAGEWAY","SICK BAY","BRIG","TOOL ROOM"]
ROOM_TEXT=[("","") ,
("You are in the ship's FOOD LOCKER.  There is some fruit","here, but you will have to REVEAL it by name."),
("As you might expect, the laundry room is a mess. The","PIRATES are lucky their moms aren't here to see it."),
("From the deck of the BASE CANARD, you can see","PIRATE ISLAND a short distance to the NORTH."),
("Here in the ship's CODE ROOM, secret coded messages","are enciphered and deciphered."),
("The SEA WATER isn't cold and you can see a SANDY","BEACH just to the NORTH."),
("Here in the ARMORY is where the PIRATES keep their weapons.","It looks as if they've taken all but one of them away."),
("You are on the BEACH of a beautiful, tropical island.","The warm sun quickly dries your clothes."),
("In this part of the BEACH, waves crash over the rocks.","For a moment, you forget the danger you are in."),
("There are FISH in the TIDE POOL.","You'll need to try your hand at spear-fishing."),
("Here at the UPPER BEACH, The sand is firmer.","To the EAST you can see WOODS."),
("The WOODED AREA you are in is quite small.","The trees are tall, with long, straight limbs."),
("You are on the side of the island's one hill.","The path is steep and hasn't been used much."),
("From the top of the hill, you see the ship to the SOUTH.","Your attention, however, is focused on the poor fellow before you."),
("The gate of the PIRATE'S FORT is wide open. You sense","danger and hope that you are dressed appropriately."),
("The PIRATE'S rude HUT is also messy.","The PIRATES need to learn more self-discipline."),
("The fearsome-looking PIRATES are standing around the","COALS of a once-roaring campfire. BE CAREFUL!"),
("The prisoners locked inside the GATE are glad to see you at first.","But when you don't UNLOCK the GATE, they move to the far side."),
("You are in the dark, dank ship's PASSAGEWAY.","You can see light at the top of the stairs."),
("Here in the SICK BAY, you can find something to take for the","malarial fever you picked up in the tropics."),
("You find yourself tied up with ropes in the BRIG of a PIRATE","SHIP. The foul odor suggests deferred maintenance."),
("The TOOL ROOM is empty except for one tool left behind. You","will have to unscramble the name of the tool and REVEAL it.")]
MOVEMENT=[[0,0,0,0,0,0],[3,0,0,0,0,0],[0,0,3,0,0,0],[5,1,4,2,0,18],[0,0,0,3,0,0],[7,3,0,0,0,0],[0,18,0,0,0,0],[10,5,8,0,0,0],[11,0,9,7,0,0],[0,0,0,8,0,0],[14,7,11,0,0,0],[0,8,0,10,12,0],[0,0,0,0,13,11],[0,0,0,0,0,12],[17,10,15,16,0,0],[0,0,0,14,0,0],[0,0,14,0,0,0],[0,14,0,0,0,0],[6,21,19,20,3,0],[0,0,0,18,0,0],[0,0,18,0,0,0],[18,0,0,0,0,0]]
OBJECT_ALIASES={"SIGN":"SIGN*","GUNBOX":"GUNBOX*","BOX":"GUNBOX*","PIRATES":"PIRATES*","PIRATE":"PIRATES*","PRISONER":"PRISONERS*","PRISONERS":"PRISONERS*","LOCK":"LOCK*","RAT":"RAT*","ORANGE":"ORANGES","SOMETHING":"SOMETHING*","CANNON":"CANNON*"}
INITIAL_OBJECTS={1:["SOMETHING*","SIGN*"],2:["SOMETHING*","SIGN*"],3:["CANNON*"],4:["SIGN*"],6:["SOMETHING*","SIGN*"],9:["FISH"],11:["CNBAHR*"],13:["A SICK AND HUNGRY HERMIT*"],15:["GUNBOX*","EKY*"],16:["PIRATES*","COALS"],17:["PRISONERS*","LOCK*"],18:["SIGN*"],19:["SOMETHING*","SIGN*"],20:["SOMETHING*","SIGN*"],21:["VLHSOE*"]}

class PirateIslandGame(AdventureBase):
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME; room_names=ROOM_NAMES; room_text=ROOM_TEXT
    movement=MOVEMENT; object_aliases=OBJECT_ALIASES; initial_objects=INITIAL_OBJECTS; start_room=20; load_is_restore=True
    def game_starter(self):
        print("                WELCOME TO PIRATE ISLAND\n")
        print("PIRATES, danger, secret codes and spear-fishing await.")
        print("Use VERB OBJECT commands. Scrambled/SOMETHING objects must often be REVEALed by name.")
        input("Happy Adventuring! Press ENTER to begin.")
    def describe_events(self):
        hints={8:"A cat strolls by hunting for something.",30:"A PARROT squawks, TAKE QUININE!",60:"The PARROT squawks, change your outfit!",80:"The PARROT squawks, If A is 1, what is B?",100:"A PARROT squawks, SHARPEN BRANCH, Matey."}
        if self.turn_number in hints: print(hints[self.turn_number])
        if self.flags[9]==2 and self.room==16 and self.flags[8]==0 and self.flags[2]==0:
            print("The PIRATES notice your CLOTHES and recapture you."); self.room=20; return True
        if self.flags[9]==0 and self.room==16 and self.flags[2]==0:
            print("The PIRATES eye you suspiciously - You'd better leave"); self.flags[9]=1; return True
        if self.flags[9]==1 and self.room==16: self.flags[9]=2
        if self.room==3 and self.flags[10]==0:
            print("You are too weak with malaria to climb the stairs."); self.room=18; self.described[3]=False; return True
        if self.room==18 and self.flags[11]==0:
            print("You can't move very well while tied up."); self.room=20; self.described[18]=False; return True
        return False
    def evaluate(self,verb,obj):
        if self.common_command(verb,obj): return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}:
            if self.room==6 and obj.startswith("PORT"): self.move("W","")
            else: self.move(verb,obj)
            return
        if verb in {"GET","TAKE"}:
            if obj=="QUININE" and self.flags[10]: print("That should be enough."); return
            if obj=="BRANCH" and self.room==11 and self.flags[19]==0: print("PARROT won't let me...wants to be CALLed by name."); return
            if obj=="FISH" and self.carry_index("SPEAR") is None: print("You'll need a SPEAR"); return
            if obj.startswith("COAL") and self.carry_index("SHOVEL") is None: print("You'll need something to carry it in."); return
            ok=self.standard_get(obj)
            if ok and obj=="QUININE": self.flags[10]=1
            if ok and obj=="CLOTHES": print("GETting something is not the same as WEARing it")
            return
        if verb in {"PUT","DROP","GIVE"}:
            if self.carry_index(obj) is None: print(f"You don't have the {obj}"); return
            if obj=="FISH" and self.room==13 and self.flags[7]==0: print("Cure the scurvy first."); return
            if obj=="FISH" and self.flags[5]==0: print("COOK it first"); return
            if obj=="ORANGES" and self.room==13 and self.flags[7]==0:
                self.flags[7]=1; self.set_object(13,0,"A still hungry HERMIT*"); print("OK"); return
            if obj=="FISH" and self.room==13 and self.flags[8]==0:
                self.flags[8]=1; self.set_object(16,0,"EMPTY"); self.set_object(13,0,"EMPTY")
                print("The grateful HERMIT leaves to fire the CANNON in order to lure the PIRATES to the SHIP."); return
            self.standard_drop(obj); return
        if verb=="FEED": print("Try: GIVE FISH"); return
        if verb=="KILL": print("Who do you think you are, Rambo?"); return
        if verb in {"WEAR","CHANGE"}:
            if obj=="CLOTHES" and self.carry_index("CLOTHES") is not None: self.flags[2]=1; print("Now you look somewhat like a PIRATE.")
            elif obj=="CLOTHES": print("GET CLOTHES first")
            else: print("Didn't help. Try something different.")
            return
        if verb in {"CUT","TRIM","SHARPEN","CARVE"}:
            idx=self.carry_index(obj)
            if idx is None: print("You don't have the BRANCH."); return
            if self.carry_index("SWORD") is None: print("You'll need a cutting instrument."); return
            self.inventory[idx]="SPEAR"; print("You now have a fine SPEAR."); return
        if verb=="READ":
            if obj!="SIGN*": print("I only READ SIGNS*"); return
            print("It says:")
            messages={1:"I'm a color, I'm a fruit, I'm a lovely thing to be; Feed me to that HERMIT guy, 'cause he lacks vitamin C.",2:"No, No, No, Not open; What, oh what, do I wear? I must change my whole look, or face the PIRATES' glare.",4:"Just in from the A1 code service: 20-8-5 16-1-18-18-15-20'19 14-1-13-5 9-19 2-9-12-12.",6:"One letter is silent, Like the k in knife; This truly fine weapon, May yet save a life.",18:"Foot is to shoe as hand is to glove. Cut is to knife as dig is to ________. Sugar is to horse as cracker is to __________. Switch is to light as ________ is to lock.",19:"What starts with a Q, And ends with an E; A medicine strong, Tastes bitter to me.",20:"He hides on the ship, And he's no human being; REVEAL what he is, And your ropes he'll be freeing."}
            print(messages.get(self.room,"Nothing useful here.")); return
        if verb=="REVEAL":
            reveals={"BRANCH":(12,11,0),"KEY":(21,15,1),"SHOVEL":(15,21,0),"SWORD":(16,6,0),"CLOTHES":(17,2,0),"QUININE":(18,19,0),"ORANGES":(20,1,0)}
            if obj=="RAT*" and self.room==20 and self.flags[11]==0:
                self.set_object(20,0,"RAT*"); self.flags[11]=1; print("The RAT* has gnawed through your ropes!"); return
            if obj in reveals:
                flag,room,slot=reveals[obj]
                if self.room==room and self.flags[flag]==0:
                    self.flags[flag]=1; self.set_object(room,slot,obj); print("OK"); return
            if obj in {"MOUSE","MICE"}: print("You are thinking too small.")
            elif obj.startswith("CLOS"): print("Try a different spelling.")
            elif obj=="KNIFE": print("Ouch! Better not.")
            else: print("Nothing happened. Try something else.")
            return
        if verb in {"COOK","HEAT","WARM","ROAST"}:
            if self.carry_index(obj) is None: print("You don't have the fish")
            elif self.carry_index("COALS") is None: print("You'll need to GET the COALS")
            else: self.flags[5]=1; print("OK")
            return
        if verb in {"UNLOCK","OPEN"}:
            if obj=="GUNBOX*": print("You'll need a crowbar to OPEN it"); return
            if obj in {"LOCK*","GATE","DOOR"}:
                if self.carry_index("KEY") is None: print("You'll need the KEY")
                elif self.flags[8]==0: print("The PIRATES recapture you as you try to UNLOCK the GATE"); self.room=20
                else: print("OK"); self.game_state=1
                return
            print("Nothing opens."); return
        if verb=="CLIMB": print("Too difficult." if obj.startswith("TREE") else "Try: GO UP."); return
        if verb in {"CALL","NAME","SAY"}: print("Just type the name you were going to CALL."); return
        if verb in {"FISH","CATCH"}: print("Try: GET FISH"); return
        if verb in {"EAT","CONSUME"}: print("Save the food for the hermit."); return
        if verb=="BILL":
            if self.room==11: self.flags[19]=1; print("The PARROT flies over and affectionately bites your nose.")
            else: print("Not here")
            return
        if verb=="POLLY": print("The male PARROT is quite offended."); return
        if verb=="USE": print("To do what? Be more specific."); return
        print("I don't know that verb")
    def closing(self): print("\n ***** HOORAY FOR YOU!! YOU'VE WON PIRATE ISLAND!! *****" if self.game_state==1 else "\nThis game is over.")
def main(): PirateIslandGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
