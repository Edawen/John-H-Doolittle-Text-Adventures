# Build and Run — Midnight Emergency by John H Doolittle

## Requirements

- Python 3.10 or newer recommended.
- Standard library only.
- Windows 10/11, Linux, or another platform with a normal console Python.

There is no native compilation step and therefore no Makefile is required.

## Windows

```bat
py midnight_emergency.py
```

The included `.bat` launcher may also be used.

To run the verified walkthrough through redirected standard input:

```bat
py midnight_emergency.py < docs\Midnight-Emergency-solution.txt
```

## Linux / POSIX

```sh
python3 midnight_emergency.py
```

Or:

```sh
./run_midnight_emergency.sh
```

Redirected walkthrough:

```sh
python3 midnight_emergency.py < docs/Midnight-Emergency-solution.txt
```

## Tests

From the project root:

```bat
py -m unittest discover -s tests -v
```

The test suite compiles/imports the port, verifies the unique save filename and JSON save policy, and executes the full solution by redirecting the solution file into the game process.

## Save location

`SAVE GAME` creates `midnight_emergency_by_john_h_doolittle_save.json` beside the Python files. `RESTORE GAME` reads the same file.
