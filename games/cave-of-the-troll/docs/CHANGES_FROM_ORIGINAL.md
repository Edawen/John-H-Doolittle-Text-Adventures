# Changes from the Turbo BASIC original — Cave of the Troll by John H Doolittle

## Deliberate platform changes

- Turbo BASIC was converted to Python 3 and organized into a game class plus a small common engine.
- `CLS`, `LOCATE`, `DELAY`, `BEEP`, DOS launch instructions, and floppy/disk prompts were removed or reduced to plain console output. They do not alter puzzle state.
- The old encoded save file was replaced with readable, game-specific JSON: `cave_of_the_troll_by_john_h_doolittle_save.json`.
- The save filename is unique so multiple Doolittle games may coexist in one folder.
- The active classroom/session logging and statistics system was removed completely.
- The original fixed limits of five carried items and fifteen object slots per room are preserved.
- The original 300-turn session limit is preserved.
- The original one/two-word parser style and object naming conventions are preserved.

## Game-specific correction or clarification

The supplied BASIC calls the program TROLL and its winning text points the player toward the later TOWNHOUSE adventure. The Python package uses the supplied catalog title **Cave of the Troll** and is standalone. DOS-era prompts about inserting a disk and starting the next program were not retained. No gameplay rule was changed by this packaging change.

## Original source

No corrections were written back into `CAVE_ORIGINAL_TURBO_BASIC.BAS`. That file is the unchanged supplied historical source; fixes and modernization exist only in the Python implementation and are documented here.
