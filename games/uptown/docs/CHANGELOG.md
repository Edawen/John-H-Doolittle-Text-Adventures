# Changelog — Uptown by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `UPTOWN.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `uptown_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Uptown-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The Turbo BASIC evaluator contains `CASE ",DRINK","IMBIBE"`. The embedded leading comma makes an ordinary `DRINK` command unreachable. The Python port accepts both `DRINK` and `IMBIBE`, preserving the intended response. This same correction was documented in the Boardwalk port.
