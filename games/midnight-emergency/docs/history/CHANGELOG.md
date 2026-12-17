# Changelog — Midnight Emergency by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `MIDNIGHT.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `midnight_emergency_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Midnight-Emergency-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The uploaded file is named `MIDNIGHT.BAS`, while the program itself identifies as `TOWNHOUSE` / `THE TOWNHOUSE ADVENTURE` and tells DOS users to run `TOWNHOUSE`. The Python project uses the supplied catalog title **Midnight Emergency** while documenting and preserving that historical internal name in the archived source.
