# Legacy Classroom Reporting System — Midnight Emergency by John H Doolittle

This document describes historical code present in the archived Turbo BASIC source. **None of this subsystem executes in the Python port.**

## What the source did

The BASIC program begins with a `LOGON` routine that asks for a `YOUR NAME-NUMBER PLEASE` value and stores it in `ANSWER$(0)` together with the current time and date. During play, entered commands are copied into `ANSWER$(TURNNUMBER)`. At closing, the program reads a pre-existing `REPORT.DTA`, updates numeric fields, rewrites that file, and appends per-session information to `TOWNDATA.TXT`.

For this game, the source writes the game result to numeric `DTA(7)` and adds elapsed-time data to `DTA(32)`. Other per-session values vary by game; the unchanged BASIC source is authoritative for the exact historical record layout.

## Why it was removed

The supplied materials do not provide enough information to safely reconstruct the meaning and lifecycle of the complete shared `REPORT.DTA` dataset or the downstream classroom-analysis workflow. The user also requested that classroom/session/statistics code be removed rather than partially emulated.

Accordingly the Python program contains no active:

- name-number/student identifier prompt;
- `ANSWER$` command-history array;
- `REPORT.DTA` reads or writes;
- `TOWNDATA.TXT` creation/appending;
- classroom timing/statistics aggregation;
- reporting-only counters or logic-analysis fields.

This removal does not affect the documented game solution or win condition.
