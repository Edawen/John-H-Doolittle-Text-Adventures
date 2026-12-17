"""Console identity, per-user storage and version-one save compatibility.

ETC maintenance by Edward Teach Computing, 2026. Original games by John H.
Doolittle. No game logic lives here. Each game ships its own copy so an
extracted source distribution never imports another title's implementation.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path
from collections.abc import Callable


def unique_pairs(pairs: list[tuple[str, object]]) -> dict:
    """Reject ambiguous identity and save records instead of silently taking the last value."""
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return result


def identity() -> dict:
    """Explain damaged installations without trying to write into the installation directory."""
    try:
        return load_identity()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Cannot load etc-identity.json. Restore the game files. {error}") from None


def load_identity() -> dict:
    """Load the selected project's identity from source or read-only bundle resources."""
    root = Path(sys._MEIPASS) if getattr(sys, "frozen", False) else Path(__file__).resolve().parents[1]
    info = json.loads((root / "etc-identity.json").read_text(encoding="utf-8"),
                      object_pairs_hook=unique_pairs)
    if not isinstance(info, dict):
        raise ValueError("Invalid project identity")
    for key in ("ETC_ORGANIZATION_NAME", "ETC_COPYRIGHT_NOTICE", "title", "module"):
        value = info.get(key)
        if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1 or value.strip() != value:
            raise ValueError(f"Invalid identity field {key}")
    return info


def save_path(filename: str) -> Path:
    """Keep player data outside both the installation and PyInstaller's temporary directory."""
    info = identity()
    if os.name == "nt":
        folder = Path(os.environ.get("APPDATA") or Path.home() / "AppData/Roaming")
        vendor = info["ETC_ORGANIZATION_NAME"]
    else:
        folder = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
        vendor = info["ETC_ORGANIZATION_NAME"].lower().replace(" ", "-")
    if not folder.is_absolute():
        raise ValueError("A per-user data directory must be absolute")
    return folder / vendor / info["title"] / filename


def write_save(path: Path, data: dict) -> None:
    """Replace one JSON slot only after successfully flushing a complete sibling file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8",
                                         delete=False, suffix=".tmp") as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def read_save(path: Path, game, title: str, schema: str | int) -> dict:
    """Check the legacy arrays against this game's live capacities before applying any field."""
    record = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    if not isinstance(record, dict) or record.get("format") != schema or record.get("program") != title:
        raise ValueError("Unsupported format or different game")

    def items(values, length, kind):
        """Keep BASIC's fixed slots and sentinel row intact."""
        return isinstance(values, list) and len(values) == length and all(type(v) is kind for v in values)

    room = record.get("room")
    rows = record.get("room_objects")
    extra = record.get("extra", {})
    if not (type(room) is int and 1 <= room < len(game.room_objects)
            and items(record.get("inventory"), len(game.inventory), str)
            and items(record.get("flags"), len(game.flags), int)
            and items(rows, len(game.room_objects), list)
            and all(items(row, len(ref), str) for row, ref in zip(rows, game.room_objects))
            and items(record.get("described", game.described), len(game.described), bool)
            and isinstance(extra, dict) and all(type(v) is int for v in extra.values())
            and (schema == 1 or type(record.get("total_paid")) is int)):
        raise ValueError("Damaged save data")
    return record


def launch(play: Callable[[], None], title: str, version: str) -> None:
    """Keep the continuous transcript intact between the credit and the closing footer."""
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    info = identity()
    notice = info["ETC_COPYRIGHT_NOTICE"].upper()
    banner = f"{title} | Python adaptation v{version}"
    print(banner)
    print("ETC maintenance only | " + notice)
    if sys.argv[1:] == ["--version"]:
        return
    if sys.argv[1:] == ["--help"]:
        print("Run with no options. Follow the prompts. Use SAVE GAME, RESTORE GAME or QUIT.")
        print("Save directory:", save_path("slot").parent)
        return
    if sys.argv[1:]:
        raise SystemExit("Unknown option. Use --help.")
    try:
        play()
    except (KeyboardInterrupt, EOFError):
        print("\nSession closed.")
    except OSError as error:
        raise SystemExit(f"Console or file error: {error}") from None
    finally:
        print("ETC maintenance only | " + notice)
