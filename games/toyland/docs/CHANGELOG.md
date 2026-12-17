# Changelog — Toyland by John H Doolittle

## v1.0.0 — 2026-09-29

- Initial Python 3 conversion from the supplied `TOYLAND.BAS`.
- Preserved the adventure's room map, parser style, inventory limit, objects, puzzle state and win condition.
- Added substantial internal comments/docstrings and a documented reusable local runtime.
- Added game-specific JSON save file `toyland_by_john_h_doolittle_save.json`.
- Removed the incomplete classroom/session/statistics subsystem from active code.
- Archived the original Turbo BASIC source unchanged under `docs/`.
- Added `docs/Toyland-solution.txt` and verified a complete stdin-redirected playthrough.
- Added Windows/Linux launchers, tests and maintenance documentation.

### Game-specific note

The original turn loop contains a leftover `IF TOTAL=41` condition inherited from the earlier TROLL/Cave framework even though Toyland's active toy exchange completes at four toys. The Python port uses the actual Toyland puzzle state (`toy_count == 4`) and does not carry forward that unrelated 41-cent condition.
