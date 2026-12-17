# Changelog — Cave of the Troll by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `CAVE.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `cave_of_the_troll_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Cave-of-the-Troll-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The supplied BASIC calls the program TROLL and its winning text points the player toward the later TOWNHOUSE adventure. The Python package uses the supplied catalog title **Cave of the Troll** and is standalone. DOS-era prompts about inserting a disk and starting the next program were not retained. No gameplay rule was changed by this packaging change.
