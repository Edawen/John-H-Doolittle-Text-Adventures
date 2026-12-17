# Build and Run

Boardwalk is a Python program and does not require a compilation step.

## Requirements

- Python 3.10 or newer recommended.
- No third-party packages.
- Terminal/console capable of ordinary text input and output.

## Windows 10/11

From File Explorer, double-click `run_boardwalk.bat`.

From Command Prompt or PowerShell:

```text
py boardwalk.py
```

If the Python launcher is unavailable:

```text
python boardwalk.py
```

## Linux

```bash
chmod +x run_boardwalk.sh
./run_boardwalk.sh
```

or:

```bash
python3 boardwalk.py
```

## Redirected-input walkthrough

The program accepts redirected standard input. From the project root on Windows:

```text
py boardwalk.py < docs\Boardwalk-solution.txt
```

On Linux:

```bash
python3 boardwalk.py < docs/Boardwalk-solution.txt
```

The first line of `docs/Boardwalk-solution.txt` is deliberately blank to satisfy the introductory Enter-key prompt. The following commands solve the adventure from start to finish.

## Test

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Save location

The save is created beside `boardwalk.py` as:

`boardwalk_by_john_h_doolittle_save.json`

It is not included in the distribution ZIP because it is runtime player state.
