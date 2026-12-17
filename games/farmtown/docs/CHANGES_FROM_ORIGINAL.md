# Changes from the Turbo BASIC original — Farmtown by John H Doolittle

## Deliberate platform changes

- Turbo BASIC was converted to Python 3 and organized into a game class plus a small common engine.
- `CLS`, `LOCATE`, `DELAY`, `BEEP`, DOS launch instructions, and floppy/disk prompts were removed or reduced to plain console output. They do not alter puzzle state.
- The old encoded save file was replaced with readable, game-specific JSON: `farmtown_by_john_h_doolittle_save.json`.
- The save filename is unique so multiple Doolittle games may coexist in one folder.
- The active classroom/session logging and statistics system was removed completely.
- The original fixed limits of five carried items and fifteen object slots per room are preserved.
- The original 300-turn session limit is preserved.
- The original one/two-word parser style and object naming conventions are preserved.

## Game-specific correction or clarification

The original initialization contains the apparent typo `ROOMBOJECT$(6,6)="EMPTYSAW"`. The later `REVEAL SAW` logic clearly uses `ROOMOBJECT$(6,6)`, so the Python initialization uses the intended room-object slot. This is documented as a source correction rather than silently reproduced.

## Original source

No corrections were written back into `FARMTOWN_ORIGINAL_TURBO_BASIC.BAS`. That file is the unchanged supplied historical source; fixes and modernization exist only in the Python implementation and are documented here.
