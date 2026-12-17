# Maintenance Handoff — Midnight Emergency by John H Doolittle

**Current release: v1.0.0**

The authoritative runnable implementation is `midnight_emergency.py` plus `adventure_engine.py`. The historical source is `docs/MIDNIGHT_ORIGINAL_TURBO_BASIC.BAS` and must remain unchanged.

## Known-good verification

Run:

```bat
py -m unittest discover -s tests -v
```

and separately, if desired:

```bat
py midnight_emergency.py < docs\Midnight-Emergency-solution.txt
```

The full solution must terminate at the normal win condition.

## Maintenance rules

1. Preserve original room numbering; index 0 is intentionally unused.
2. Keep each project self-contained; do not replace its local `adventure_engine.py` with a dependency on another game folder.
3. Keep save filenames unique.
4. Do not reintroduce classroom/session logging unless complete historical requirements become available and the project explicitly chooses to restore it.
5. Do not edit the archived BASIC source. Document source defects in `CHANGES_FROM_ORIGINAL.md` and fix only the Python port.
6. Update `CHANGELOG.md`, `VERSION` in the main Python module, tests and README together when releasing a new version.
7. Re-run the redirected solution after any parser, movement, inventory, save or puzzle change.
