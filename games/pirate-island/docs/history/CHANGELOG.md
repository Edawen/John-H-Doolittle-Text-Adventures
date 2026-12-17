# Changelog — Pirate Island by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `PIRATE.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `pirate_island_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Pirate-Island-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

No gameplay typo had to be deliberately repaired for the verified solution path. The Python port normalizes the old scrambled-object/reveal conventions into explicit state transitions while retaining the same player commands and puzzle dependencies.
