# Runtime and system map

Each title starts in `src/<module>.py`. The source entry point loads the local identity module, emits version and attribution, then calls the existing game loop. The PyInstaller console bootloader packages the interpreter, the same modules and the game's identity resource. The temporary extraction area supplies read-only program resources.

## Data flow

The loop accepts one input line, parses a verb and optional object, applies a game-specific action or common command, updates state and prints feedback. Room tables preserve their BASIC indexing. The eight related games inherit from a private copy of `AdventureBase`. Boardwalk keeps its own dataclass and loop. The test fixture and solution are never imported into the player executable.

`SAVE GAME` serializes the v1 state under the active user's profile. A flushed temporary sibling replaces the slot atomically. `RESTORE GAME` checks the schema, game identity, room bounds, inventory, flag and object arrays before applying state. The session turn counter stays local. Save only from one instance per title at a time.

## Build dependencies and boundaries

The collection task dispatcher restricts GAME to `shared/catalog.json`. Each game's Makefile uses its own `tools/task.py` and pinned lock. No installed shared Python package, classroom reporting, network service, custom game assets, registry state or external configuration is needed. The original BASIC programs are archival text. No build or test runs them.

Boardwalk's changed closing hint covers both the EXE and Python script. The title **Midnight Emergency** retains **Townhouse** in the opening text. Historical conversion notes may contain puzzle details.
