# Midnight Emergency change history

## v1.0.1 · 2026-12-16

Maintenance of the supplied v1.0.0 port. Prepared a Windows x64 console package, documented Make workflows and kept the game self-contained. The legacy JSON slot now lives in the user profile. Saving replaces the file atomically. Restoration checks game identity and array shapes before applying state. Added original-transcript regression tests and separate source and binary archives.

## v1.0.0 · Imported baseline

[Earlier version history](docs/history/CHANGELOG.md) and [original port README](docs/history/README.md) are historical records. Their build paths and save locations predate the current layout. The original Turbo BASIC source is retained unchanged under `docs/MIDNIGHT_ORIGINAL_TURBO_BASIC.BAS`.
