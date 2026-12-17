# Windows development and local release preparation

Use 64-bit Windows and CPython 3.12 or later. The release build used CPython 3.12.10 x64. Install the Python launcher and confirm `py -3.12 --version`. The game itself uses only the standard library.

Get [xPack Windows Build Tools 4.4.1-3 for x64](https://github.com/xpack-dev-tools/windows-build-tools-xpack/releases/download/v4.4.1-3/xpack-windows-build-tools-4.4.1-3-win32-x64.zip) or use a compatible GNU Make. For that exact download, verify the ZIP before extracting it.

```powershell
(Get-FileHash .\xpack-windows-build-tools-4.4.1-3-win32-x64.zip -Algorithm SHA256).Hash
```

Expected SHA-256 is `113d4dfdbbc56dc9b865c9f75d38cd0da82f0d7094187e6f7a803fe6eef1d218`. Extract it and add the folder containing `bin\make.exe` to your user PATH by selecting that `bin` directory. Open a new terminal and confirm `make --version` reports GNU Make. The tested version is 4.4.1. Recipes use Windows Command Prompt.

Run `make setup` before using development targets. It creates a local `.venv` and installs the exact Windows wheels listed with hashes in `requirements-build.txt`. For a different supported interpreter, pass the same override to every target, for example `make setup PYTHON="py -3.13"`. Availability of matching wheels and qualification on later interpreters must be checked separately. For a dedicated external environment set `ETC_VENV` to an absolute virtual environment path. Setup uses pip, so the first install needs a package index or a local wheel directory supplied through `PIP_FIND_LINKS` and `PIP_NO_INDEX=1`.

The collection Makefile creates a single root environment after checking the common lock across the nine game folders. From an individual folder `make setup` creates a game-specific environment. The source ZIP contains that game's complete folder and a README pointing back to the collection online. No build step requires another game's engine or access to ETC infrastructure.

| Command | What it does |
|---|---|
| `make help` | List game slugs and tasks |
| `make setup` | Prepare tools in the collection environment |
| `make run GAME=uptown` | Play exactly one title |
| `make test` | Run Python tests for every game |
| `make lint` | Run Ruff on maintained Python in each game |
| `make check` | Validate identities, versions, dependencies, lint and Python tests |
| `make build` | Build one-file Windows console executables |
| `make package` | Use the existing builds to create individual distributions |
| `make verify` | Verify package membership, both hash lists, Windows metadata and extracted-game sessions |
| `make release` | Run check, build, package and verify without publishing |
| `make clean` | Remove generated game build and distribution folders. Save any needed outputs elsewhere first |

Append `GAME=<slug>` to select one title. For example, `make release GAME=midnight-emergency` writes six files into `games/midnight-emergency/dist/`. Keep the output of each game in its own folder and record the tag and commit when preparing a release. Rebuild after source changes. The build procedure is reproducible with the stated inputs. Binary timestamps and build paths can affect the bytes.

```
boardwalk            cave-of-the-troll    cursed-castle
farmtown             hangtown             midnight-emergency
pirate-island        toyland              uptown
```

A local check never rewrites maintained code. Only setup installs pinned packages. The historical shell launchers are conveniences for source users. Windows x64 is the tested release platform.
