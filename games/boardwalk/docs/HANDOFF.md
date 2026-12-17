# Maintainer Handoff

## Current release

**Boardwalk by John H Doolittle — Python port v1.0.3**

## Authoritative files

For gameplay implementation, `boardwalk.py` is authoritative.

For historical comparison, `docs/BOARDWALK_ORIGINAL_TURBO_BASIC.BAS` is the untouched supplied source. Its SHA-256 is recorded in `SOURCE_AND_COPYRIGHT.md`.

## Maintenance priorities

1. Preserve room numbers, flag numbers, and core puzzle ordering unless a change is explicitly intended.
2. Keep the Python runtime free of the incomplete legacy classroom/reporting subsystem.
3. Do not infer undocumented `REPORT.DTA` fields.
4. Document any source correction in both code comments and `CHANGES_FROM_ORIGINAL.md`.
5. Keep the save filename unique to this game.
6. Keep the tested walkthrough at `docs/Boardwalk-solution.txt`; its leading blank line is required for redirected input.
7. Run the regression tests and redirected-input walkthrough before packaging a release.

## Known intentionally preserved quirk

The original basketball branch checks `FLAG(5)` but does not visibly set it after a successful shot. The Python port currently preserves that behavior rather than guessing at an intended fix.

## Legacy reporting

The original reporting code remains visible only in the archived BASIC source and is analyzed in `LEGACY_REPORTING_SYSTEM.md`. It is not part of the Python game engine.

## Packaging checklist

- `boardwalk.py`
- `README.md`
- launchers
- `tests/`
- all `docs/` files
- original BASIC source under `docs/`
- `docs/Boardwalk-solution.txt`
- no generated save file
- no `__pycache__`
- successful `py_compile`
- successful unit tests
- successful redirected-input solution run
