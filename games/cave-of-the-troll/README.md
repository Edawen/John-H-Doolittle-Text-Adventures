# Cave of the Troll by John H Doolittle

**Python port version: 1.0.0**

An eight-room cave adventure in which the player solves the broom/key sequence, collects four coins worth exactly 41 cents, and pays the troll to escape.

The supplied description attributes the original Turbo BASIC game to **John H. Doolittle**, says it was used in his *Scientific Thinking in Psychology* class at California State University, California, dates it to **circa 1990** with updates through 1996, and says the source was released in 2023. The untouched supplied BASIC source is retained under `docs/`.

## Run

Windows 10/11:

```bat
py cave_of_the_troll.py
```

Or double-click/run the included launcher. Linux/macOS:

```sh
python3 cave_of_the_troll.py
```

The port uses only the Python standard library. No compilation, Makefile, or third-party package is required.

## Complete automated walkthrough

A verified start-to-finish command file is included in `docs/Cave-of-the-Troll-solution.txt`. On Windows CMD:

```bat
py cave_of_the_troll.py < docs\Cave-of-the-Troll-solution.txt
```

On a POSIX shell:

```sh
python3 cave_of_the_troll.py < docs/Cave-of-the-Troll-solution.txt
```

The leading blank line(s) in the solution file satisfy the game's introductory `Press ENTER` prompt(s). **Do not delete them.**

## Save and restore

Use `SAVE GAME` and `RESTORE GAME`. The portable JSON save is named:

`cave_of_the_troll_by_john_h_doolittle_save.json`

The filename is game-specific so these ports can be run from the same directory without overwriting one another's saves. The turn counter is intentionally session-local and is not written to the save, matching the practical behavior of restarting the old program and then restoring gameplay state.

## Project layout

- `cave_of_the_troll.py` — game-specific Python implementation with internal documentation.
- `adventure_engine.py` — documented common runtime copied into this project so the ZIP is self-contained.
- `README.md` — this file.
- `run_*.bat` / `run_*.sh` — convenience launchers.
- `docs/` — original Turbo BASIC source, solution file, architecture/conversion/provenance/reporting documentation.
- `tests/` — regression and full redirected-input solution tests.

## Preservation policy

Gameplay data and dependencies needed to solve the adventure were ported. The old classroom/session-analysis subsystem was **not** ported: no student name-number prompt, `REPORT.DTA`, `TROLDATA.TXT`, command-history recording, elapsed-time aggregation, or related statistics are active in the Python program. See `docs/LEGACY_REPORTING_SYSTEM.md` and `docs/PRESERVED_AND_REMOVED.md`.

The original BASIC file is preserved unchanged. SHA-256: `7ff46bacf4b6a31a3ee58fbd845ff3da789a2a7640a2fbd7b9275560e8b77bd7`.
