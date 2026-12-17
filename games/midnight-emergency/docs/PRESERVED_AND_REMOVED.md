# Preserved and Removed — Midnight Emergency by John H Doolittle

## Preserved

- room graph and starting room;
- room/object data needed for gameplay;
- five-item inventory and fifteen room-object slots;
- directional movement and one/two-word command model;
- object aliases and `*` non-carryable convention;
- puzzle flags, automatic events, dependencies, hazards and win condition;
- 300-turn session limit and near-limit save warning;
- SAVE/RESTORE as player commands, modernized to JSON;
- major original player-facing puzzle text and clues;
- the original Turbo BASIC source itself, unchanged under `docs/`.

## Replaced with Python equivalents

- BASIC arrays -> Python lists/dictionaries;
- `SELECT CASE` command handling -> Python methods/conditionals;
- encoded BASIC save stream -> readable JSON;
- `INKEY$` intro waits -> `input()`;
- DOS executable invocation -> Python launch scripts.

## Intentionally removed

- LOGON/name-number data collection;
- command-session recording;
- `REPORT.DTA`;
- `TOWNDATA.TXT`;
- classroom/statistics aggregation and reporting-only counters;
- screen cursor positioning, clearing, timed delays and beeps;
- obsolete disk-in-drive prompts and chained DOS launch instructions.

See `CHANGES_FROM_ORIGINAL.md` for game-specific corrections.
