# Changelog — Farmtown by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `FARMTOWN.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `farmtown_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Farmtown-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The original initialization contains the apparent typo `ROOMBOJECT$(6,6)="EMPTYSAW"`. The later `REVEAL SAW` logic clearly uses `ROOMOBJECT$(6,6)`, so the Python initialization uses the intended room-object slot. This is documented as a source correction rather than silently reproduced.
