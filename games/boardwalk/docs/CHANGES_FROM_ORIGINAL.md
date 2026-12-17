# Changes from the Original Turbo BASIC Program

This file lists intentional differences between the historical Turbo BASIC source and the active Python port.

## 1. Project name

The packaged project is titled **Boardwalk by John H Doolittle** to keep the original game name together with author attribution.

## 2. Python program structure

The BASIC program's `SHARED` variables and subroutines were converted to a `BoardwalkGame` dataclass with methods. Immutable room data remains at module scope.

## 3. Save filename and format

Original:

`BOARDSAV.BAS`

Python:

`boardwalk_by_john_h_doolittle_save.json`

JSON replaces the BASIC scheme that added four to each character code before writing strings. The Python filename is intentionally specific to this game so different games can share one directory without overwriting one another's saves.

The turn counter is intentionally **not** stored. The original BASIC save routine did not write `TURNNUMBER`, and the game specifically instructed the player near turn 300 to save, quit, restart, and restore. Omitting it preserves that reset behavior.

## 4. Classroom/reporting subsystem removed

The Python runtime does not implement `REPORT.DTA`, `BOARDATA.TXT`, name-number collection, command-history collection, or classroom/session statistics. Supporting external information was incomplete, so no speculative replacement was created.

See `LEGACY_REPORTING_SYSTEM.md`.

## 5. `DRINK` command correction

The original evaluator contains:

```basic
CASE ",DRINK","IMBIBE"
```

The leading comma is inside the first quoted token. As written, a normal `DRINK` command does not match the string `,DRINK`.

The Python port interprets this as an apparent source typo and accepts:

```text
DRINK
IMBIBE
```

Both produce the original response:

```text
Andrea says that you are not thirsty.
```

This is a narrow parser correction, not a redesign of the command.

## 6. Player identification prompt removed

The BASIC `LOGON` subroutine asks for `YOUR NAME-NUMBER PLEASE` and appends time/date. That information only feeds the legacy reporting path, so the Python game starts without collecting it.

## 7. Console facilities modernized

BASIC-specific `CLS`, `LOCATE`, `DELAY`, `BEEP`, and `INKEY$` operations were simplified for a portable terminal program. They do not affect puzzle state.

## 8. Save error handling

Python catches ordinary file/JSON errors during `RESTORE GAME` and prints a readable error rather than terminating on an unhandled file error.

## 9. Internal documentation expanded

The Python source contains module documentation, class/method docstrings, flag descriptions, table-format explanations, and comments around puzzle transitions to aid learning and maintenance.

## 10. Redirected-input solution file

The Python port can read commands from redirected standard input, for example:

```text
py boardwalk.py < docs\Boardwalk-solution.txt
```

A complete tested solution is distributed as `docs/Boardwalk-solution.txt`. This is packaging/test material added for the Python port; it is not part of the original Turbo BASIC source. The solution file begins with a blank line because the Python introduction retains the original wait-for-Enter behavior before the command loop starts.

## Preserved quirks

The port avoids silently "fixing" unrelated historical behavior. For example, the original `SHOOT` branch tests `FLAG(5)` but does not set it; the Python port preserves that behavior rather than guessing at a correction.
