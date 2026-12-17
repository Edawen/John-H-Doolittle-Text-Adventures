# Architecture

## Design goal

Keep the conversion easy to compare with the Turbo BASIC source while providing a maintainable Python implementation with no third-party dependencies.

## Files

`boardwalk.py`
: Complete playable Python program.

`README.md`
: Project overview and primary run instructions.

`run_boardwalk.bat`, `run_boardwalk.sh`
: Convenience launchers for Windows and Linux.

`tests/test_boardwalk.py`
: Standard-library regression tests.

`docs/`
: Historical source and maintenance documentation.

## Static data

The module-level constants define the immutable game world:

- `ROOM_NAMES`
- `ROOM_TEXT`
- `MOVEMENT`
- `OBJECT_ALIASES`
- `DIRECTION_INDEX`
- `DIRECTION_NAMES`

They correspond closely to Turbo BASIC `DATA` blocks.

## Runtime state

`BoardwalkGame` owns mutable state:

- current room;
- current per-run turn number;
- flags;
- inventory;
- room object slots;
- whether each room has already received its long description;
- total dollars paid toward the gown.

No global mutable classroom/session log is maintained.

## Command flow

1. `main()` constructs `BoardwalkGame`.
2. `run()` displays the intro and starts turns.
3. `describe()` displays the room and applies automatic arrival events.
4. `read_command()` obtains one normalized command.
5. `evaluate()` dispatches the command.
6. Focused helper methods handle signs, guessing, payments, reveal puzzles, construction, and persistence.
7. `closing()` prints the final game result only.

## Persistence

Gameplay state is written to JSON beside `boardwalk.py` under the unique name:

`boardwalk_by_john_h_doolittle_save.json`

The save does not contain player identity, command history, timestamps, course metrics, or reporting statistics.

## Compatibility principle

Where an original behavior is odd but internally consistent, the port generally preserves it. Corrections should be narrow, documented, and supported by the source. The `DRINK` typo correction is the current example.
