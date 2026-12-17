# Changes from the Turbo BASIC original — Hangtown by John H Doolittle

## Deliberate platform changes

- Turbo BASIC was converted to Python 3 and organized into a game class plus a small common engine.
- `CLS`, `LOCATE`, `DELAY`, `BEEP`, DOS launch instructions, and floppy/disk prompts were removed or reduced to plain console output. They do not alter puzzle state.
- The old encoded save file was replaced with readable, game-specific JSON: `hangtown_by_john_h_doolittle_save.json`.
- The save filename is unique so multiple Doolittle games may coexist in one folder.
- The active classroom/session logging and statistics system was removed completely.
- The original fixed limits of five carried items and fifteen object slots per room are preserved.
- The original 300-turn session limit is preserved.
- The original one/two-word parser style and object naming conventions are preserved.

## Game-specific correction or clarification

The original `SCORE` routine examines only the first ten room-object slots in Hangtown Square. The Python port preserves that rule. The supplied solution therefore deposits only treasures there instead of filling those score-visible slots with expendable non-treasure items.

## Original source

No corrections were written back into `HANGTOWN_ORIGINAL_TURBO_BASIC.BAS`. That file is the unchanged supplied historical source; fixes and modernization exist only in the Python implementation and are documented here.
