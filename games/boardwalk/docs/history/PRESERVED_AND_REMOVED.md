# Preserved and Removed Features

This document defines the boundary of the Python conversion. It is intended to prevent later maintainers from confusing an intentional omission with an accidental loss.

## Preserved gameplay

The Python version preserves the game itself, including:

- all 33 numbered locations;
- the original room names and movement table;
- six movement directions: north, south, east, west, up, and down;
- the five-item inventory limit;
- 15 object slots per room;
- asterisk-marked non-carryable scenery objects;
- the original object aliases such as `SIGN` -> `SIGN*` and `BALL` -> `BASKETBALL`;
- the mostly two-word command grammar;
- one-letter movement commands;
- first-visit versus repeat-visit room descriptions;
- the roller-coaster/hiccups event;
- basketball and sailor sequence;
- driftwood/mobile sequence;
- three Andrea word puzzles;
- recycler and vending-machine exchanges;
- metal detector/key event;
- locker, wetsuit, and SCUBA sequence;
- five-switch storage-room door combination;
- orange/guard sequence;
- oyster/starfish/pearl/jeweler sequence;
- Seal Rock bridge and pelican sequence;
- fish-market exchange;
- $115 gown purchase sequence;
- the final gown/woman win condition;
- the original 300-turn per-run limit and turn-295 warning;
- save and restore of gameplay state.

Original-era wording, capitalization, spelling, humor, and period slang are retained wherever practical rather than silently modernized.

## Replaced implementation details

These functions remain, but their implementation changed for Python portability:

### Turbo BASIC fixed arrays -> Python lists

Room, movement, flag, object, and inventory data are represented with Python lists. Room index 0 remains unused so source room numbers still correspond directly to Python indices.

### BASIC `DATA`/`READ` -> Python constants and initialization tables

Static room descriptions and movement data are Python module constants. Initial room-object placement is expressed as a Python tuple list.

### Screen functions

`CLS`, `LOCATE`, `DELAY`, `BEEP`, and `INKEY$` do not have direct equivalents in the command-line port. Output is printed normally and the intro uses `input()` to wait for Enter.

### BASIC save format -> JSON

The original `BOARDSAV.BAS` character-shift encoding was replaced with readable JSON. The new file is named:

`boardwalk_by_john_h_doolittle_save.json`

The unique filename prevents collisions with other converted games run from the same directory.

## Intentionally removed from active Python code

The following original features are not part of the Python runtime:

- name-number/student identifier prompt;
- date/time appended to the identifier;
- storage of every command entered during the session;
- elapsed-session timing used for classroom reporting;
- `REPORT.DTA` reading and rewriting;
- `BOARDATA.TXT` append logging;
- aggregate classroom/statistics updates;
- counters that existed only to feed the reporting system, including total word-guess count and lock-attempt count;
- the `LOGIC$` reporting string used to record an affirming-the-consequent exercise;
- `SLAMMER`, which is initialized and reported by the supplied source but has no complete functional definition in the supplied program.

These were removed rather than partially emulated because the complete external data, report schema, and surrounding classroom system were not supplied.

## Deliberately not reconstructed

No guesses were made about the meaning of undocumented `REPORT.DTA` fields. The Python program does not create a fake `REPORT.DTA`, a replacement student database, or a partial statistics system.

For a source-level analysis of the legacy subsystem, see `LEGACY_REPORTING_SYSTEM.md`.
