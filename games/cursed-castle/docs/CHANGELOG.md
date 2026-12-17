# Changelog — Cursed Castle by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `CURSED.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `cursed_castle_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Cursed-Castle-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The Python port preserves the separate giant-turn concept from `GYNTURN` as saved gameplay state named `extra["giant_turn"]`. Turbo BASIC screen clearing, delays and beeps were removed because they are presentation details rather than puzzle state.
