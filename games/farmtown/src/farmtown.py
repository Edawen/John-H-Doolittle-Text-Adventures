#!/usr/bin/env python3
"""Farmtown by John H Doolittle — Python 3 port.

Original author: John H. Doolittle. Supplied history: written circa 1989,
updated through 1996, source released in 2023.

This port preserves the 21-room map, five-item inventory, highway/flare
hazard, farm chores, stew, bottle recycling, gas-can objective, riddles,
300-turn session limit, and the original two-word command style. The old
classroom/session reporting system (LOGON, REPORT.DTA, FARMDATA.TXT, command
history, timers and aggregate statistics) is deliberately absent.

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
# Principal BASIC flags track the sawn tree, fed pigs/cows/ducks, revealed
# tools/fruit, dug potatoes, sleeping farmer, road flare, five recycled
# bottles, filled gas can, and delayed hints.
PROGRAM_TITLE = "Farmtown by John H Doolittle"
VERSION = "1.0.1"
SAVE_FILENAME = "farmtown_by_john_h_doolittle_save.json"

ROOM_NAMES = ["", "RABBIT'S WARREN", "STREAM", "CORNFIELD", "PASTURE", "PIG STY",
              "STORAGE SHED", "BARN", "POND", "GARDEN", "BARNYARD", "FARMHOUSE",
              "HIGHWAY", "HIGHWAY", "HIGHWAY", "HIGHWAY", "HIGHWAY", "HIGHWAY",
              "RECYCLING CENTER", "STREET", "GAS STATION", "CAR PARKED ON SOUTH SIDE OF HIGHWAY"]
ROOM_TEXT = [("","") ,
 ("The eyes of the rabbit sitting outside his warren are more", "orange than pink.  Too much vitamin A!"),
 ("Though the gurgle is friendly enough,", "STICK'S STREAM is more dangerous than it looks."),
 ("Here at KELLOG'S CORNFIELD,", "You see plenty of pig food."),
 ("Here at PIZENSIGH'S PASTURE, we see the dangers of over-", "grazing.  The grass is too short to eat."),
 ("Here at the INNAH PIG STY, The scene reminds you of your", "school cafeteria on a rainy day."),
 ("There are tools and fruit in the MAGICAL STORAGE SHED,", "but you have to ask for them by name.  Weird."),
 ("The BARN smells, well, like a barn.  No wonder people", "held barn dances out of door whenever possible."),
 ("If the DUCKS weren't so grouchy, this POND", "would be a good place to spend some time."),
 ("Some vandalous animal has dug up and stolen all of the", "CARROTS, but you may still find some POTATOES."),
 ("Watch your step!", "This has been a very active BARNYARD."),
 ("What we have here in the FARMHOUSE is a very crabby FARMER", "who seems to be waiting for someone to fix supper."),
 ("HIGHWAY"," "), ("HIGHWAY"," "), ("HIGHWAY"," "), ("HIGHWAY"," "), ("HIGHWAY"," "),
 ("The sound of the trucks barreling by on the narrow", "HIGHWAY is quite deafening."),
 ("Here at the SAVE OUR GLASS RECYCLING CENTER,", "nothing is wasted."),
 ("MAIN STREET could just as easily", "have been called ONLY STREET."),
 ("The semi-automated GAS STATION", "is quite deserted."),
 ("You are out of gas and money, parked along the SOUTH SIDE OF", "A busy HIGHWAY.  You recall passing a town a little way back.")]
MOVEMENT=[[0,0,0,0,0,0],
 [0,2,0,0,0,0],[1,4,0,0,0,0],[0,0,4,0,0,0],[2,7,5,3,0,0],[0,0,0,4,0,0],
 [0,0,7,0,0,0],[4,10,8,6,0,0],[0,0,0,7,0,0],[0,0,10,0,0,0],[7,14,11,9,0,0],
 [0,0,0,10,0,0],[0,0,13,12,0,0],[0,0,14,12,0,0],[10,19,15,13,0,0],
 [0,0,16,14,0,0],[0,21,17,15,0,0],[0,0,17,16,0,0],[0,0,19,0,0,0],
 [14,0,20,18,0,0],[0,0,0,19,0,0],[16,0,0,0,0,0]]
OBJECT_ALIASES={"SIGN":"SIGN*","RABBIT":"RABBIT*","TREE-BRIDGE":"TREE-BRIDGE*","BRIDGE":"TREE-BRIDGE*",
 "TREE":"TREE*","STUMP":"STUMP*","COWS":"COWS*","PIGS":"PIGS*","FRUIT":"FRUIT*","TOOLS":"TOOLS*",
 "DUCKS":"DUCKS*","FARMER":"FARMER*","STOVE":"STOVE*","POT":"POT*","CAN":"GAS-CAN","PEAR":"PEARS",
 "CARROT":"CARROTS","PAIR":"PEARS","FLAIR":"FLARE"}
INITIAL_OBJECTS={1:["SIGN*","RABBIT*","CARROTS"],2:["EMPTYTREE-BRIDGE*"],3:["SIGN*","CORN"],
 4:["TREE*","COWS*","EMPTYBOTTLE","EMPTYBOTTLE"],5:["PIGS*","EMPTYBOTTLE"],
 6:["FRUIT*","TOOLS*","SIGN*","EMPTYPEARS","EMPTYHOE","EMPTYSAW"],7:["HAY","PITCHFORK","MEAT","EMPTYBOTTLE"],
 8:["DUCKS*","EMPTYBOTTLE"],9:["SIGN*","EMPTYPOTATOES"],10:["SIGN*"],
 11:["SIGN*","FARMER*","STOVE*","POT*","GAS-CAN","BREAD"],18:["SIGN*","EMPTYDOLLAR"],
 19:["SIGN*"],20:["SIGN*"],21:["SIGN*","EMPTYFLARE"]}

class FarmtownGame(AdventureBase):
    """Runtime state and puzzle logic for the FARMTOWN.BAS conversion."""
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME
    room_names=ROOM_NAMES; room_text=ROOM_TEXT; movement=MOVEMENT
    object_aliases=OBJECT_ALIASES; initial_objects=INITIAL_OBJECTS; start_room=21; load_is_restore=True

    def game_starter(self):
        """Print the original-style introduction and consume its Enter prompt."""
        print("                WELCOME TO FARMTOWN\n")
        print("Stop vegetating and come away with me on an exciting adventure")
        print("to FARMTOWN, home of the rutabaga!  You'll DIG the rural life")
        print("along a dangerous HIGHWAY.  Cope with the wild hare!")
        print("MAKE STEW!  GET GAS!\n")
        print("Give COMMANDs as verb then object, such as GO NORTH, READ SIGN,")
        print("DIG POTATOES, and REVEAL APPLES.  N/S/E/W/U/D also work.")
        print("Objects ending in * are scenery and cannot be carried.")
        input("If done taking notes, press ENTER to begin")

    def _five_bottles_at_recycler(self):
        """Equivalent of BASIC FNFIVEBOTTLES: count bottles in room 18."""
        return sum(1 for x in self.room_objects[18] if x == "BOTTLE") == 5

    def describe_events(self):
        """Apply automatic room hazards, rewards, and delayed hints."""
        if self.room==18 and self._five_bottles_at_recycler() and self.flags[12]==0:
            self.set_object(18,1,"DOLLAR"); self.flags[12]=1
            print("Five bottles!  The recycling center has produced a DOLLAR.")
        if self.room==2 and self.flags[2]==0:
            print("The narrow stream is too deep to cross"); self.room=4; return True
        if self.room==10 and self.flags[11]==0:
            self.room=14
            print("The blast of air of a big truck going by blows you back to")
            print("the SOUTH SIDE OF THE HIGHWAY.  They should slow down!")
            return True
        if self.flags[18]==0 and self.turn_number>30:
            self.flags[18]=1; print("An outrageously dressed passerby tells you your outfit lacks flair")
        if self.flags[19]==0 and self.flags[11]==0 and self.turn_number>50 and self.room==14:
            self.flags[19]=1; print("Maybe I should DROP the REVEALed FLARE here.")
        return False

    def _reveal_bottle_if_drop(self,obj):
        """Handle the cow/pig/duck bottle rewards before the actual DROP."""
        if obj=="HAY" and self.room==4 and self.carry_index("HAY") is not None and self.flags[6]==0:
            self.set_object(4,2,"BOTTLE"); self.flags[6]=1; print("As the COWS move to the HAY, you see a BOTTLE")
        elif obj=="CORN" and self.room==5 and self.carry_index("CORN") is not None and self.flags[3]==0:
            self.set_object(5,1,"BOTTLE"); self.flags[3]=1; print("As the PIGS come over you see a BOTTLE")
        elif obj=="BREAD" and self.room==8 and self.carry_index("BREAD") is not None and self.flags[5]==0:
            self.set_object(8,1,"BOTTLE"); self.flags[5]=1; print("As the DUCKS move, you see a BOTTLE")

    def evaluate(self,verb,obj):
        """Execute one parsed command while retaining the BASIC puzzle rules."""
        if self.common_command(verb,obj): return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}: self.move(verb,obj); return
        if verb in {"GET","TAKE","ACQUIRE"}:
            if obj=="CARROTS" and self.room!=1: print("They aren't here"); return
            if obj=="PEARS" and self.room==1 and self.present_index("PEARS") is None: print("The RABBIT won't let me"); return
            if self.room==6 and obj in {"FRUIT*","TOOLS*","TOOL*"}: print("READ SIGN*"); return
            if obj=="HAY" and self.carry_index("PITCHFORK") is None: print("You'll need the PITCHFORK"); return
            if obj=="HAY" and self.room==7 and self.flags[4]==0 and self.first_empty_inventory() is not None:
                print("Moving the HAY REVEALs a BOTTLE"); self.set_object(7,3,"BOTTLE"); self.flags[4]=1
            if obj=="POTATOES" and self.flags[9]==0: print("DIG them up first"); return
            if obj=="GAS-CAN" and self.flags[10]==0: print("The FARMER won't let you"); return
            if obj=="GAS": print("Try FILL GAS-CAN"); return
            if obj=="CARROTS": print("DROP only at FARMHOUSE!")
            self.standard_get(obj); return
        if verb in {"PUT","DROP","GIVE","LEAVE"}:
            if obj=="FLARE" and self.room!=14: print("Not here"); return
            if obj=="CARROTS" and self.room!=11: print("Not here"); return
            self._reveal_bottle_if_drop(obj)
            if obj=="FLARE" and self.room==14 and self.carry_index("FLARE") is not None and self.flags[11]==0:
                self.flags[11]=1; print("Traffic has slowed.  You can now GO NORTH")
            self.standard_drop(obj); return
        if verb in {"LOOK","EXAMINE","INSPECT"}:
            print("Try READ SIGN*" if obj=="SIGN*" else "I don't see anything unexpected"); return
        if verb=="READ":
            if obj!="SIGN*": print("I only READ SIGNS*"); return
            messages={
              1:"I'm so sick of CARROTS, / They're all that I eat; / A nice piece of fresh fruit, / Would sure be a treat.",
              3:"Santa's last word, / Or is it a greeting? / GET this good tool, / And STEW you'll be eating.",
              6:"You need to ask for something specific like REVEAL APPLES or REVEAL SHOVEL",
              9:"A fruit named for two, / Like shoes, socks and aces; / Whose shape is unique, / And curvy in places.",
              10:"Hundreds of teeth, / Of steel not enamel; / When you don't push, / You pull on my handle.",
              11:"Recipe for FARMER's STEW: DROP MEAT, POTATOES and CARROTS here, And type MAKE STEW",
              18:"Leave 5 BOTTLES here and GET a DOLLAR",
              19:"My red glow of caution, / You start with a scratch; / Or a way of doing, / With style and panache.",
              20:"DROP a DOLLAR and FILL your GAS-CAN with a gallon of gas to win the game.",
              21:"An object in this car, / Will help you with your chores; / So come back when you know, / Say its name and it's yours."}
            print("It says:"); print(messages.get(self.room,"Nothing useful here.")); return
        if verb in {"DRINK","EAT"}: print("This is not the time to worry about your stomach"); return
        if verb=="CLIMB": print("Easy Tarzan!" if obj=="TREE*" else "Come down from there!"); return
        if verb=="MILK": print("Oh, leave them alone!"); return
        if verb=="KILL": print("Mellow out, it's only a game!"); return
        if verb in {"DIG","HOE"}:
            if obj!="POTATOES": print("Try DIG POTATOES"); return
            if self.carry_index("HOE") is not None and self.room==9 and self.flags[9]==0:
                print("THERE THEY ARE!"); self.set_object(9,1,"POTATOES"); self.flags[9]=1
            else: print("You'll need the right tool")
            return
        if verb in {"MAKE","PREPARE"}:
            if obj!="STEW": print("Try MAKE STEW"); return
            for ingredient,msg in (("MEAT","Where's the MEAT?"),("POTATOES","Where're the POTATOES?"),("CARROTS","Where're the CARROTS?")):
                if self.present_index(ingredient) is None: print(msg); return
            if self.flags[10]==0:
                print("The FARMER ate all of your delicious STEW and fell asleep")
                self.set_object(11,1,"SLEEPING-FARMER*"); self.flags[10]=1
            else: print("Not again")
            return
        if verb=="CROSS": print("Try N or GO NORTH" if obj=="HIGHWAY" else "Don't be CROSS!"); return
        if verb=="ENTER": print("No go, sorry"); return
        if verb=="SAY": print("Just type the word you were going to say"); return
        if verb=="SAW":
            if obj=="TREE*" and self.carry_index("SAW") is not None and self.flags[2]==0:
                print("Timber!  I see a BOTTLE in the hollow STUMP*"); self.flags[2]=1
                self.set_object(2,0,"TREE-BRIDGE*"); self.set_object(4,0,"STUMP*"); self.set_object(4,3,"BOTTLE")
            else: print("You need a SAW and a TREE")
            return
        if verb=="FEED": print("Try GIVE CORN or GIVE BREAD or GIVE HAY"); return
        if verb=="NO": print("Fascinating"); return
        if verb=="FILL":
            if obj=="TANK": print("Just PUT GAS-CAN in the car"); return
            if obj=="POT*": print("Just PUT the ingredients in the FARMHOUSE"); return
            if obj!="GAS-CAN": print("Are you sure it isn't full already?"); return
            if self.flags[13]==1: print("You did that!"); return
            if self.room!=20: print("GO to the GAS STATION"); return
            if self.present_index("GAS-CAN") is None: print("PUT GAS-CAN here"); return
            if self.present_index("DOLLAR") is None: print("PUT DOLLAR here"); return
            print("With the gas, you are able to drive home,")
            print("Happy in the knowledge that you are awesome!")
            print("You've won FARMTOWN; now on to HANGTOWN!")
            self.game_state=1; self.flags[13]=1; return
        if verb in {"START","DRIVE"}:
            if obj!="CAR": print("Try DRIVE CAR"); return
            if self.present_index("GAS-CAN") is None or self.flags[13]==0: print("PUT the GAS-CAN in the car when it is full"); return
            print("As you drive home, you congratulate yourself on winning the FARMTOWN ADVENTURE!  GOOD WORK!!"); self.game_state=1; return
        if verb=="REVEAL":
            reveals={"PEARS":(7,6,3),"HOE":(8,6,4),"FLARE":(16,21,1),"SAW":(15,6,5)}
            if obj in reveals:
                flag,room,slot=reveals[obj]
                if self.flags[flag]==0:
                    self.flags[flag]=1; self.set_object(room,slot,obj)
                    print("The FLARE will light when DROPped." if obj=="FLARE" else "OK"); return
            print("Didn't work"); return
        if verb in {"FLARE","FLAIR"}: print("Try REVEAL FLARE"); return
        if verb in {"LIGHT","IGNITE","STRIKE"}: print("OK" if obj=="FLARE" else "That wouldn't be safe"); return
        if verb=="USE": print("To do what.  Be more specific."); return
        print("I don't know that verb")

    def closing(self):
        if self.game_state==1: print("\n *****   HOORAY FOR YOU!!  YOU'VE WON THE GAME!!  ****")
        else: print("\nThis game is over.")

def main(): FarmtownGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
