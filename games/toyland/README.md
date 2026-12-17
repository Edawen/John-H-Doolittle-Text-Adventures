# Toyland by John H Doolittle

**Python port version: 1.0.0**

An eight-room toy-factory adventure in which the player helps Andrea solve a word puzzle, reveals four toys, trades them for a charger, and recharges her batteries.

The supplied description attributes the original Turbo BASIC game to **John H. Doolittle**, says it was used in his *Scientific Thinking in Psychology* class at California State University, California, dates it to **circa 1990** with updates through 1996, and says the source was released in 2023. The untouched supplied BASIC source is retained under `docs/`.

## Run

Windows 10/11:

```bat
py toyland.py
```

Or double-click/run the included launcher. Linux/macOS:

```sh
python3 toyland.py
```

The port uses only the Python standard library. No compilation, Makefile, or third-party package is required.

## Complete automated walkthrough

A verified start-to-finish command file is included in `docs/Toyland-solution.txt`. On Windows CMD:

```bat
py toyland.py < docs\Toyland-solution.txt
```

On a POSIX shell:

```sh
python3 toyland.py < docs/Toyland-solution.txt
```

The leading blank line(s) in the solution file satisfy the game's introductory `Press ENTER` prompt(s). **Do not delete them.**

## Save and restore

Use `SAVE GAME` and `RESTORE GAME`. The portable JSON save is named:

`toyland_by_john_h_doolittle_save.json`

The filename is game-specific so these ports can be run from the same directory without overwriting one another's saves. The turn counter is intentionally session-local and is not written to the save, matching the practical behavior of restarting the old program and then restoring gameplay state.

## Project layout

- `toyland.py` — game-specific Python implementation with internal documentation.
- `adventure_engine.py` — documented common runtime copied into this project so the ZIP is self-contained.
- `README.md` — this file.
- `run_*.bat` / `run_*.sh` — convenience launchers.
- `docs/` — original Turbo BASIC source, solution file, architecture/conversion/provenance/reporting documentation.
- `tests/` — regression and full redirected-input solution tests.

## Preservation policy

Gameplay data and dependencies needed to solve the adventure were ported. The old classroom/session-analysis subsystem was **not** ported: no student name-number prompt, `REPORT.DTA`, `TOYDATA.TXT`, command-history recording, elapsed-time aggregation, or related statistics are active in the Python program. See `docs/LEGACY_REPORTING_SYSTEM.md` and `docs/PRESERVED_AND_REMOVED.md`.

The original BASIC file is preserved unchanged. SHA-256: `b316c99315955b1449c84b3d843640d9baae997e03fad5ac0d94a3363665f77b`.
