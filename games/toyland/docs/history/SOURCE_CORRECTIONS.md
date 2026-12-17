# Source Carryover Note

The Toyland turn loop still contains `IF TOTAL=41 THEN FLAG(1)=1`, a condition inherited from the earlier Cave/TROLL framework where the goal was 41 cents. Toyland's active exchange logic instead awards the charger when four toys have been deposited.

The Python port follows the active Toyland puzzle: four toys produce the charger and charging Andrea produces the win. The unrelated 41-cent carryover is not used. The original BASIC source remains unchanged.
