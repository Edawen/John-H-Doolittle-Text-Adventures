#!/usr/bin/env python3
"""Cursed Castle by John H Doolittle — Python 3 port.

Original author: John H. Doolittle. Supplied history: written circa 1990,
updated through 1996, source released in 2023.

The port preserves the 16-room castle, fire/oatmeal chain, giant timer and
sword interaction, pump/water puzzle, five treasures, SCORE win condition,
parser/inventory limits, and 300-turn session limit.  LOGON, REPORT.DTA,
CURSDATA.TXT, name-number capture, command history, and reporting statistics
are deliberately removed from active code.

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
# Principal BASIC flags: 1 game state; 2 fire; 3 oatmeal; 4 throne broken;
# 6 water; 7 pump oiled; 8 giant fled; 10 sword acquired; 11 gold dug.
# ``extra["giant_turn"]`` represents the original GYNTURN puzzle timer.
PROGRAM_TITLE="Cursed Castle by John H Doolittle"; VERSION="1.0.1"; SAVE_FILENAME="cursed_castle_by_john_h_doolittle_save.json"
ROOM_NAMES=["","DUNGEON","STAIRCASE","ARMORY","STAIRCASE","WALK-IN FIREPLACE","BANQUET HALL","THRONE ROOM","COURTYARD","GATEHOUSE","BLACKSMITH'S","STABLES","STAIRCASE","DRAWING ROOM","BEDCHAMBER","BEDCHAMBER","TOWER"]
MOVEMENT=[[0,0,0,0,0,0],[0,0,2,0,0,0],[0,3,0,1,4,0],[2,0,0,0,0,0],[0,6,0,0,12,2],[0,0,6,0,0,0],[4,7,8,5,0,0],[6,0,0,0,0,0],[11,10,9,6,0,0],[0,0,0,8,0,0],[8,0,0,0,0,0],[0,8,0,0,0,0],[14,15,0,13,16,4],[0,0,12,0,0,0],[0,12,0,0,0,0],[12,0,0,0,0,0],[0,0,0,0,0,12]]
OBJECT_ALIASES={"SIGN":"SIGN*","PEARL":"PEARLS!","PEARLS":"PEARLS!","OIL":"HAIR-OIL","HAIR":"HAIR-OIL","GOLD":"GOLD!","KETTLE":"KETTLE*","FIRE":"FIRE*","GIANT":"GIANT*","THRONE":"THRONE*","PUMP":"PUMP*","FLINT":"FLINT-STEEL","STEEL":"FLINT-STEEL","RUBY":"RUBIES!","RUBIES":"RUBIES!","DIAMOND":"DIAMONDS!","DIAMONDS":"DIAMONDS!","EMERALD":"EMERALDS!","EMERALDS":"EMERALDS!"}
INITIAL_OBJECTS={1:["EMPTYGOLD!"],3:["EMPTYSWORD"],5:["KETTLE*","EMPTYFIRE*"],6:["EMPTYGIANT*"],7:["SIGN*","THRONE*"],8:["PUMP*"],9:["EMPTYSHOVEL","EMPTYBUCKET"],10:["FLINT-STEEL"],11:["STRAW","EMPTYOATS"],13:["EMPTYHAIR-OIL","EMPTYPEARLS!","SIGN*"],14:["EMPTYRUBIES!"],15:["EMPTYEMERALDS!"],16:["EMPTYDIAMONDS!","AXE"]}
class CursedCastleGame(AdventureBase):
    program_title=PROGRAM_TITLE; version=VERSION; save_filename=SAVE_FILENAME; room_names=ROOM_NAMES; movement=MOVEMENT; object_aliases=OBJECT_ALIASES; initial_objects=INITIAL_OBJECTS; start_room=6; load_is_restore=True
    def reset_game_state(self): self.extra={"giant_turn":0}
    def game_starter(self):
        print("          WELCOME TO CURSED CASTLE!\n")
        print("In a dream you find yourself cold and hungry in an abandoned Scottish castle.")
        print("Build a fire, make oatmeal, face the GIANT, and recover the castle treasures.")
        print("Use VERB OBJECT commands such as BUILD FIRE, OIL PUMP, DIG DIRT, CHOP THRONE.")
        input("If you're through taking notes, press the Enter key to begin")
    def describe_events(self):
        if self.room==1 and self.flags[9]==0: self.flags[9]=1; print("The dungeon has the only dirt floor in the castle.")
        if self.room==7 and self.flags[15]==0: self.flags[15]=1; print("The throne is sturdy and made out of wood.")
        if self.room==11 and self.flags[12]==0: self.flags[12]=1; print("The straw here is as dry as tinder.")
        if self.room==8 and self.flags[13]==0: self.flags[13]=1; print("The rusty water pump needs to be oiled.")
        if self.flags[3]==1 and self.flags[8]==0:
            self.extra["giant_turn"]=int(self.extra.get("giant_turn",1))+1
            if self.extra["giant_turn"]>=10 and self.carry_index("SWORD") is None:
                print("The GIANT drags you back to the warm hall; says he hates cold food."); self.extra["giant_turn"]=1; self.room=6; return True
            if self.extra["giant_turn"]>=10: self.extra["giant_turn"]=1
        if self.room==6 and self.carry_index("SWORD") is not None and self.flags[8]==0:
            self.flags[8]=1; self.set_object(6,0,"EMPTY"); self.set_object(9,0,"SHOVEL"); print("The cowardly GIANT flees at the sight of the sword!"); return True
        return False
    def evaluate(self,verb,obj):
        if self.common_command(verb,obj): return
        if verb in {"AWAKEN","WAKE"}: self.game_state=2; return
        if verb in {"GO","MOVE","N","S","E","W","U","D"}: self.move(verb,obj); return
        if verb in {"GET","TAKE","PLUCK","EXTRACT","PULL"}:
            if self.room==7 and obj.endswith("!"): print("Best leave the treasures here, love"); return
            if obj=="WATER":
                if self.carry_index("BUCKET") is None: print("GET the BUCKET")
                elif self.flags[7]==0: print("OIL the PUMP first. It's rusty.")
                elif self.room!=8: print("GO to the courtyard")
                else: self.flags[6]=1; print("The BUCKET is full of nice WATER.")
                return
            ok=self.standard_get(obj,got_text="Got it.")
            if ok and obj=="SWORD": self.flags[10]=1
            return
        if verb in {"PUT","DROP","GIVE"}:
            if obj=="SWORD": print("You'll need the SWORD."); return
            self.standard_drop(obj); return
        if verb=="READ":
            if obj=="SIGN*" and self.room==7: print("It says - DROP TREASURES! such as GOLD! here and type SCORE")
            elif obj=="SIGN*" and self.room==13: print("Recipe for OATMEAL -> DROP OATS and water BUCKET at kettle and MAKE OATMEAL")
            else: print("Try READ SIGN*")
            return
        if verb in {"OIL","LUBRICATE","GREASE","HAIR-OIL"}:
            if self.carry_index("HAIR-OIL") is None: print("You don't have the HAIR-OIL")
            elif self.room==8: self.flags[7]=1; print("Now you can GET the WATER.")
            else: print("You are in the wrong place")
            return
        if verb=="DRINK": print("You are not thirsty"); return
        if verb=="EAT": print("MAKE OATMEAL first" if self.flags[3]==0 else "You are in the wrong place"); return
        if verb in {"BREAK","CHOP","CUT"}:
            if self.flags[4]==1: print("The only thing worth breaking was the THRONE")
            elif self.room!=7: print("GO to the throne room")
            elif self.carry_index("AXE") is None: print("GET the AXE")
            else:
                idx=self.carry_index("AXE"); self.inventory[idx]="EMPTY"; self.flags[4]=1; self.set_object(7,1,"WOOD"); print("Whew! Now you have some WOOD for a fire")
            return
        if verb=="STRIKE": print("Try -   MAKE FIRE"); return
        if verb=="FILL": print("Try -   GET WATER"); return
        if verb=="PUMP": print("Try -   GET WATER"); return
        if verb=="SCORE":
            if self.room!=7: print("Return to the THRONE ROOM"); return
            score=sum(20 for x in self.room_objects[7][:10] if x.endswith("!")); print(f"Your SCORE is {score}")
            if score==100: self.game_state=1; print("YOU WIN!!!!!  FANTASTIC JOB!!!")
            else: print(f"{100-score} points to go!")
            return
        if verb in {"DIG","SHOVEL"}:
            if self.carry_index("SHOVEL") is None: print("GET the SHOVEL")
            elif self.room!=1: print("The floor is solid rock here")
            elif self.flags[11]==1: print("Nothing else to DIG")
            else: self.flags[11]=1; self.set_object(1,0,"GOLD!"); print("YOU HIT SOMETHING!")
            return
        if verb in {"KILL","MURDER","SLAY"}: print("GET a suitable weapon"); return
        if verb in {"MAKE","BUILD","PREPARE","COOK"}:
            if self.room!=5: print("GO to the FIREPLACE"); return
            if obj=="FIRE*":
                if self.flags[2]==1: print("There is a fire!"); return
                for needed in ("FLINT-STEEL","STRAW","WOOD"):
                    if self.present_index(needed) is None: print(f"DROP {needed} here"); return
                self.flags[2]=1; self.set_object(5,1,"FIRE*"); self.set_object(9,1,"BUCKET"); self.set_object(11,1,"OATS"); self.set_object(13,0,"HAIR-OIL")
                for needed in ("FLINT-STEEL","STRAW","WOOD"):
                    idx=self.present_index(needed)
                    if idx is not None: self.set_object(5,idx,"EMPTY")
                print("You now have a lovely, warm fire"); return
            if not (obj.startswith("OAT") or obj=="FOOD"): print("Try - BUILD FIRE or MAKE OATMEAL"); return
            if self.flags[2]==0: print("BUILD FIRE first"); return
            if self.flags[3]==1: print("Once is enough!"); return
            if self.flags[6]==0: print("GET WATER in the bucket first"); return
            if self.present_index("BUCKET") is None: print("DROP BUCKET here first"); return
            if self.present_index("OATS") is None: print("DROP OATS here first"); return
            self.flags[3]=1; self.extra["giant_turn"]=1; self.set_object(6,0,"GIANT*"); self.set_object(13,1,"PEARLS!"); self.set_object(16,0,"DIAMONDS!"); self.set_object(14,0,"RUBIES!"); self.set_object(15,0,"EMERALDS!"); self.set_object(3,0,"SWORD")
            print("The oatmeal was filling. A GIANT arrives, eats the rest, pokes you, and wanders into the HALL."); return
        if verb=="USE": print("To do what? Try something more specific."); return
        print("I don't know that VERB")
    def closing(self): print("\n *****   HOORAY FOR YOU!!  YOU'VE WON THE GAME!!  ****" if self.game_state==1 else "\nThis game is over.")
def main(): CursedCastleGame().run()
if __name__ == "__main__":
    from etc_runtime import launch
    launch(main, PROGRAM_TITLE, VERSION)
