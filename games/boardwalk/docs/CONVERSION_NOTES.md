# Turbo BASIC to Python Conversion Notes

## Overall approach

The conversion favors source traceability over aggressive redesign. Room numbers, flag numbers, movement-table layout, inventory size, and object-slot limits intentionally resemble the Turbo BASIC implementation.

## BASIC modules and Python equivalents

| Turbo BASIC section | Python equivalent |
|---|---|
| `LOGON` | Removed; it existed for legacy reporting identity collection. |
| `SETUP` | Dataclass initialization plus module constants. |
| `ROOMINFO` | `ROOM_NAMES` and `ROOM_TEXT`. |
| `ROOMOBJECTS` | `room_objects` list of 34 rows x 15 slots. |
| `MOVEMENTTABLE` | `MOVEMENT`. |
| `INVENTORY` | `inventory` list, five slots. |
| `OTHERS` | `__post_init__()` and `_initialize_objects()`. |
| `TURN` | `run()`. |
| `DESCRIBE` | `describe()`. |
| `GAMESTARTER` | `intro()`. |
| `MESSAGE` | `word_message()`. |
| `COMMANDS` | `read_command()`. |
| `EVALUATE` | `evaluate()` plus focused helper methods. |
| `FNPRESENT` | `present_index()`. |
| `FNCARRY` | `carry_index()`. |
| `CLOSING` | `closing()` display only; reporting/file statistics removed. |

## One-based room numbering

Python commonly uses zero-based arrays, but the port deliberately leaves index 0 unused for room-oriented data. This makes `ROOM_TEXT[25]`, `MOVEMENT[25]`, and `room_objects[25]` refer to the same room number 25 used in the BASIC source.

## Flags

The `flags` list is also larger than strictly necessary so the original flag numbers can be used directly. The class docstring documents the flags with known gameplay meaning.

## `EMPTY...` object convention

The source initializes hidden/unavailable objects with names beginning with `EMPTY`, such as `EMPTYORANGE` or `EMPTYSCUBA`. Room display ignores names whose first five characters are `EMPTY`. The Python port preserves this convention because many puzzle transitions simply replace an `EMPTY...` marker with a visible object.

## Parser

The original parser:

- converts input to uppercase;
- separates a verb from one object;
- rejects extra words;
- maps selected object aliases;
- supports one-letter movement commands.

Python uses `str.upper()` and `str.split()` to reproduce this behavior more directly.

## DRINK correction

The historical `CASE ",DRINK","IMBIBE"` appears to contain a typographical comma inside the `DRINK` token. Python accepts `DRINK` and `IMBIBE`. See `CHANGES_FROM_ORIGINAL.md`.

## Save/restore

The BASIC program obfuscates saved strings by adding 4 to each character code and reverses the transformation during restore. This is not cryptographic protection and is not portable to modern text encodings.

Python writes structured JSON instead. Only gameplay state is saved. Classroom identity/history/statistics are not saved or collected.

The original save data did not include `TURNNUMBER`; the Python format likewise omits the turn counter so the turn-295 save/quit/restore behavior remains meaningful.

## Reporting removal

The original `REPORT.DTA`/`BOARDATA.TXT` subsystem is documented historically but absent from active Python code. See `LEGACY_REPORTING_SYSTEM.md`.
