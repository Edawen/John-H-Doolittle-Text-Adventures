# Boardwalk by John H Doolittle

**Python port version:** 1.0.3  
**Original author:** John H. Doolittle  
**Original language:** Turbo BASIC  
**Original source copyright notice:** Copyright 1995 by John H. Doolittle. All rights reserved.

This project is a Python 3 conversion of **Boardwalk**, a text adventure by John H. Doolittle. The supplied description states that the game was used in his *Scientific Thinking in Psychology* class at California State University, California, was written around 1990, updated through 1996, and had its source released in 2023.

The Python port retains the 33-room game world, the original two-word command style, inventory limits, puzzles, movement, room/object state, 300-turn per-run behavior, and most original player-facing text. It uses only the Python standard library.

## Run

Python 3.10 or newer is recommended.

### Windows 10/11

Double-click:

```text
run_boardwalk.bat
```

or run:

```text
py boardwalk.py
```

### Linux

```bash
chmod +x run_boardwalk.sh
./run_boardwalk.sh
```

or:

```bash
python3 boardwalk.py
```

No compilation or third-party packages are required.

## Run the complete solution by redirected input

The game reads normal commands from standard input, so the included walkthrough can be redirected into the program from a Windows Command Prompt:

```text
py boardwalk.py < docs\Boardwalk-solution.txt
```

On Linux or other shells using `/` path separators:

```bash
python3 boardwalk.py < docs/Boardwalk-solution.txt
```

`docs/Boardwalk-solution.txt` contains a complete start-to-finish solution. Its first line is intentionally blank because the introductory screen waits for an Enter key before accepting the first game command. The remainder of the file is then consumed by the same `input()` path used during interactive play.

## Save file

`SAVE GAME` writes:

```text
boardwalk_by_john_h_doolittle_save.json
```

The game-specific name prevents this program from overwriting a generic save file used by another text adventure in the same directory.

`RESTORE GAME` reads the same file. The turn counter is intentionally not stored, matching the original BASIC save behavior.

## Important conversion boundary

The original Turbo BASIC program included classroom/session reporting code involving `REPORT.DTA`, `BOARDATA.TXT`, a name-number prompt, command-history capture, timing/statistics fields, and several counters used only for reporting. Those features are **not implemented** in the Python version because the complete external reporting data/schema was not supplied.

No substitute classroom tracking or partial logging system was invented. Gameplay state required to play and finish Boardwalk remains implemented.

See:

- `docs/PRESERVED_AND_REMOVED.md`
- `docs/CHANGES_FROM_ORIGINAL.md`
- `docs/LEGACY_REPORTING_SYSTEM.md`
- `docs/CONVERSION_NOTES.md`

## Original source

The unmodified supplied Turbo BASIC source is retained at:

```text
docs/BOARDWALK_ORIGINAL_TURBO_BASIC.BAS
```

Its SHA-256 is recorded in `docs/SOURCE_AND_COPYRIGHT.md`.

## Documentation

External documentation is kept under `docs/`:

- `ARCHITECTURE.md` — Python program structure and data model.
- `BUILD_AND_RUN.md` — Windows/Linux execution instructions.
- `CHANGELOG.md` — Python-port version history.
- `CHANGES_FROM_ORIGINAL.md` — concrete behavioral/implementation changes.
- `CONVERSION_NOTES.md` — Turbo BASIC to Python mapping notes.
- `HANDOFF.md` — maintainer handoff information.
- `LEGACY_REPORTING_SYSTEM.md` — historical analysis of `REPORT.DTA` and `BOARDATA.TXT`.
- `PRESERVED_AND_REMOVED.md` — what gameplay was preserved and what was intentionally omitted.
- `ROADMAP.md` — conservative future-maintenance ideas.
- `SOURCE_AND_COPYRIGHT.md` — provenance and copyright notes.
- `BOARDWALK_ORIGINAL_TURBO_BASIC.BAS` — original supplied source.
- `Boardwalk-solution.txt` — tested complete walkthrough for redirected standard input.

## Tests

Run the included standard-library test suite from the project directory:

```bash
python -m unittest discover -s tests -v
```

The tests check core initialization, movement, the corrected `DRINK` command, save/restore behavior, unique save filename, and representative puzzle state transitions.
