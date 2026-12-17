# Hangtown by John H Doolittle

**Python port version: 1.0.0**

A thirty-three-room western adventure with a rattlesnake and well, tea-making chain, animal-aid puzzles, jail and safe puzzles, mines, and seven treasures scored in Hangtown Square.

The supplied description attributes the original Turbo BASIC game to **John H. Doolittle**, says it was used in his *Scientific Thinking in Psychology* class at California State University, California, dates it to **circa 1989** with updates through 1996, and says the source was released in 2023. The untouched supplied BASIC source is retained under `docs/`.

## Run

Windows 10/11:

```bat
py hangtown.py
```

Or double-click/run the included launcher. Linux/macOS:

```sh
python3 hangtown.py
```

The port uses only the Python standard library. No compilation, Makefile, or third-party package is required.

## Complete automated walkthrough

A verified start-to-finish command file is included in `docs/Hangtown-solution.txt`. On Windows CMD:

```bat
py hangtown.py < docs\Hangtown-solution.txt
```

On a POSIX shell:

```sh
python3 hangtown.py < docs/Hangtown-solution.txt
```

The leading blank line(s) in the solution file satisfy the game's introductory `Press ENTER` prompt(s). **Do not delete them.**

## Save and restore

Use `SAVE GAME` and `RESTORE GAME`. The portable JSON save is named:

`hangtown_by_john_h_doolittle_save.json`

The filename is game-specific so these ports can be run from the same directory without overwriting one another's saves. The turn counter is intentionally session-local and is not written to the save, matching the practical behavior of restarting the old program and then restoring gameplay state.

## Project layout

- `hangtown.py` — game-specific Python implementation with internal documentation.
- `adventure_engine.py` — documented common runtime copied into this project so the ZIP is self-contained.
- `README.md` — this file.
- `run_*.bat` / `run_*.sh` — convenience launchers.
- `docs/` — original Turbo BASIC source, solution file, architecture/conversion/provenance/reporting documentation.
- `tests/` — regression and full redirected-input solution tests.

## Preservation policy

Gameplay data and dependencies needed to solve the adventure were ported. The old classroom/session-analysis subsystem was **not** ported: no student name-number prompt, `REPORT.DTA`, `HANGDATA.TXT`, command-history recording, elapsed-time aggregation, or related statistics are active in the Python program. See `docs/LEGACY_REPORTING_SYSTEM.md` and `docs/PRESERVED_AND_REMOVED.md`.

The original BASIC file is preserved unchanged. SHA-256: `6a8a7ee8ca6ed57ec8f0470f9653ad8d80deb667359f252eff81d0ae092d9cf3`.
