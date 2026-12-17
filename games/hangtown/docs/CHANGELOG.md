# Changelog — Hangtown by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `HANGTOWN.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `hangtown_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Hangtown-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The original `SCORE` routine examines only the first ten room-object slots in Hangtown Square. The Python port preserves that rule. The supplied solution therefore deposits only treasures there instead of filling those score-visible slots with expendable non-treasure items.
