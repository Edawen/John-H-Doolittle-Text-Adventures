# Midnight Emergency maintenance handoff

The source baseline is collection commit `c98590b`. The current version comes from `VERSION` in `src/midnight_emergency.py`. The game keeps its own copy of `src/adventure_engine.py`. No other game folder is needed. The historical opening screen says **Townhouse**. The supplied project title remains **Midnight Emergency**.

Use [build instructions](docs/BUILD.md) and [test procedures](docs/TESTING.md). Preserve the archived BASIC file and the historical documents. Keep solution text and tests separate from player guidance. Treat the parser, world data, command responses, solution outcome and v1 JSON slot as compatibility constraints. [Release notes](docs/RELEASE_NOTES.md) describe v1.0.1.

Do not replace an issued artifact. For rollback use a separate checkout of a known tag or the historical baseline and a backup copy of the corresponding save. Review [outstanding work](TODO.md) before promotion or redistribution.
