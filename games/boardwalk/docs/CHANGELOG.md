# Changelog

## 1.0.3 — 2026-09-29

- Moved the complete solution walkthrough from the project root to `docs/Boardwalk-solution.txt`.
- Documented Windows and Linux redirected-input usage for running the walkthrough automatically.
- Documented the intentionally blank first line required by the introductory Enter-key prompt.
- Added regression coverage that runs the complete solution through redirected standard input and verifies the normal winning ending.
- Bumped the Python port version and package release to 1.0.3.

## 1.0.2 — 2026-09-29

- Formalized project title as **Boardwalk by John H Doolittle**.
- Moved the unchanged original Turbo BASIC source into `docs/`.
- Added root `README.md` and expanded maintenance documentation under `docs/`.
- Removed all active legacy classroom/session reporting code from the Python runtime.
- Removed name-number collection, command-history capture, reporting counters, aggregate statistics updates, `REPORT.DTA` access, and `BOARDATA.TXT` logging.
- Added historical documentation of the removed reporting subsystem.
- Renamed save file to `boardwalk_by_john_h_doolittle_save.json` to prevent collisions with other games in the same directory.
- Corrected the apparent original `CASE ",DRINK","IMBIBE"` typo so normal `DRINK` input works.
- Documented the `DRINK` correction in source and external notes.
- Expanded Python internal comments and docstrings substantially.
- Stopped persisting the turn counter, matching the original BASIC save behavior and turn-295 restart/restore design.
- Added Windows and Linux launcher scripts.
- Added standard-library regression tests.

## 1.0.1

- Initial cleanup of the direct Python conversion.

## 1.0.0

- Initial playable Python conversion of the supplied Turbo BASIC source.
