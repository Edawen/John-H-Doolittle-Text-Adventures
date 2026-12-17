# Changes from the Turbo BASIC original — Toyland by John H Doolittle

## Deliberate platform changes

- Turbo BASIC was converted to Python 3 and organized into a game class plus a small common engine.
- `CLS`, `LOCATE`, `DELAY`, `BEEP`, DOS launch instructions, and floppy/disk prompts were removed or reduced to plain console output. They do not alter puzzle state.
- The old encoded save file was replaced with readable, game-specific JSON: `toyland_by_john_h_doolittle_save.json`.
- The save filename is unique so multiple Doolittle games may coexist in one folder.
- The active classroom/session logging and statistics system was removed completely.
- The original fixed limits of five carried items and fifteen object slots per room are preserved.
- The original 300-turn session limit is preserved.
- The original one/two-word parser style and object naming conventions are preserved.

## Game-specific correction or clarification

The original turn loop contains a leftover `IF TOTAL=41` condition inherited from the earlier TROLL/Cave framework even though Toyland's active toy exchange completes at four toys. The Python port uses the actual Toyland puzzle state (`toy_count == 4`) and does not carry forward that unrelated 41-cent condition.

## Original source

No corrections were written back into `TOYLAND_ORIGINAL_TURBO_BASIC.BAS`. That file is the unchanged supplied historical source; fixes and modernization exist only in the Python implementation and are documented here.
