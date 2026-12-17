# Building Midnight Emergency

Use 64-bit Windows and CPython 3.12 or later. The release build used CPython 3.12.10 x64. Install the Python launcher and confirm `py -3.12 --version`. The game itself uses only the standard library.

Get [xPack Windows Build Tools 4.4.1-3 for x64](https://github.com/xpack-dev-tools/windows-build-tools-xpack/releases/download/v4.4.1-3/xpack-windows-build-tools-4.4.1-3-win32-x64.zip) or use a compatible GNU Make. For that exact download, verify the ZIP before extracting it.

```powershell
(Get-FileHash .\xpack-windows-build-tools-4.4.1-3-win32-x64.zip -Algorithm SHA256).Hash
```

Expected SHA-256 is `113d4dfdbbc56dc9b865c9f75d38cd0da82f0d7094187e6f7a803fe6eef1d218`. Extract it and add the folder containing `bin\make.exe` to your user PATH by selecting that `bin` directory. Open a new terminal and confirm `make --version` reports GNU Make. The tested version is 4.4.1. Recipes use Windows Command Prompt.

Run `make setup` before using development targets. It creates a local `.venv` and installs the exact Windows wheels listed with hashes in `requirements-build.txt`. For a different supported interpreter, pass the same override to every target, for example `make setup PYTHON="py -3.13"`. Availability of matching wheels and qualification on later interpreters must be checked separately. For a dedicated external environment set `ETC_VENV` to an absolute virtual environment path. Setup uses pip, so the first install needs a package index or a local wheel directory supplied through `PIP_FIND_LINKS` and `PIP_NO_INDEX=1`.

## Build from a source ZIP or checkout

Extract `midnight-emergency-v1.0.1-Source.zip` and open its `midnight-emergency-v1.0.1` directory. In a checkout open `games/midnight-emergency`. Run the commands from the folder containing this game's Makefile.

```powershell
make help
make setup
make check
make run
make release
```

To run the program without installing build tools, use `py -3.12 src\midnight_emergency.py`. The existing `run_midnight_emergency.bat` and `run_midnight_emergency.sh` are source launchers. They do not build packages.

| Goal | Result |
|---|---|
| `make setup` | Create or reuse this game's environment and check pinned dependencies |
| `make run` | Play the Python version |
| `make test` | Run the supplied and transcript suites |
| `make lint` | Check syntax, suspect statements and undefined names with Ruff |
| `make check` | Check current metadata, dependencies, lint and tests without changing maintained files |
| `make build` | Produce `build/midnight-emergency-v1.0.1-Windows-x64.exe` using PyInstaller in one-file console mode |
| `make package` | After build, create EXE, player ZIP, source ZIP, notes and two checksum files under `dist/` |
| `make verify` | Check both manifests and every ZIP member, inspect PE metadata and test the extracted executable |
| `make release` | Execute check, build, package and verify locally |
| `make clean` | Remove generated `build/` and `dist/` only. Archive any wanted outputs first |

Use a fresh build after editing the source. Check that `dist/` contains exactly six files. Archive each title in a separate folder because the two manifest names are common. Source packages retain all build inputs and replace collection-relative README links with their GitHub destinations. Packaging does not upload files, sign binaries or create tags.

A missing interpreter usually means the Python launcher cannot find the requested version. If pip cannot find a pinned wheel, check for a Windows x64 interpreter and matching package index. Never bypass hash checking. If a build is locked, close any running copy of the executable, save required artifacts, run `make clean` and retry.
