"""Dispatch collection Make targets. Edward Teach Computing, 2026.

Keep the game entry points independent. The collection shares one environment
and never requires an installed package or an editable import of this repository.
"""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    """Restrict selection to a known game directory and report all failing titles."""
    command = sys.argv[1]
    titles = json.loads((ROOT / "shared/catalog.json").read_text(encoding="utf-8"))
    selected = os.environ.get("GAME", "")
    if selected and selected not in titles:
        raise SystemExit("Unknown GAME. Choose " + ", ".join(titles))
    if command == "help":
        print("make setup | check | lint | test | build | package | verify | release | clean")
        print("make run GAME=<slug>   (optional GAME=<slug> for other tasks)")
        print("Games:", ", ".join(titles))
        return
    if command == "run" and not selected:
        raise SystemExit("Choose a title with GAME=<slug>. See make help.")
    env = dict(os.environ)
    env.setdefault("ETC_VENV", str(ROOT / ".venv"))
    env["ETC_VENV"] = str(Path(env["ETC_VENV"]).resolve())
    failures = []
    reference = None
    for slug in ([selected] if selected else titles):
        game = ROOT / "games" / slug
        print(f"\n=== {slug} / {command} ===", flush=True)
        if command in ("setup", "check", "release"):
            lock = (game / "requirements-build.txt").read_bytes()
            if reference is not None and lock != reference:
                raise SystemExit(f"Dependency mismatch in {slug}. Use independent environments.")
            if reference is not None and command == "setup":
                continue
            reference = lock
        if command in ("check", "release"):
            common = json.loads((ROOT / "etc-identity.json").read_text(encoding="utf-8"))
            game_data = json.loads((game / "etc-identity.json").read_text(encoding="utf-8"))
            if not common.items() <= game_data.items():
                raise SystemExit("Inconsistent ETC identity in " + slug)
        code = subprocess.call([sys.executable, "-B", "tools/task.py", command], cwd=game, env=env)
        if code:
            failures.append(slug)
    if failures:
        raise SystemExit("Failed: " + ", ".join(failures))


if __name__ == "__main__":
    main()
