"""One game's local build, verification and release preparation. Edward Teach Computing, 2026.

Only setup installs pinned packages. Checks use isolated saves and no bytecode
or lint cache. All persistent generated output is confined to build/ and dist/.
"""
from __future__ import annotations

import ast
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from etc_runtime import identity  # noqa: E402

INFO = identity()
MOD = INFO["module"]
TITLE = INFO["title"]
SCRIPT = ROOT / "src" / (MOD + ".py")
ENV = Path(os.environ.get("ETC_VENV") or ROOT / ".venv").resolve()
PY = ENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
BUILD = ROOT / "build"
DIST = ROOT / "dist"


def require(condition, message):
    """Fail a release gate even when Python optimizations disable assertions."""
    if not condition:
        raise SystemExit(message)


def version():
    """Read the sole program version without importing a game or opening a player's slot."""
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    versions = [n.value.value for n in tree.body if isinstance(n, ast.Assign)
                and any(isinstance(x, ast.Name) and x.id == "VERSION" for x in n.targets)]
    require(len(versions) == 1 and re.fullmatch(r"\d+\.\d+\.\d+", versions[0]), "Invalid VERSION")
    return versions[0]


VERSION = version()
BASE = MOD.replace("_", "-") + "-v" + VERSION
STEM = BASE + "-Windows-x64"
EXE = STEM + ".exe"
BINARY = STEM + ".zip"
SOURCE = BASE + "-Source.zip"
NOTES = BASE + "-Release-Notes.md"
PAYLOAD = (EXE, BINARY, SOURCE, NOTES)
SUMS = {"SHA512SUMS.txt": "sha512", "SHA256SUMS.txt": "sha256"}


def run(*args, env=None):
    """Propagate tool failures to Make and suppress cache writes in maintained directories."""
    subprocess.run([str(PY), "-B", *map(str, args)], cwd=ROOT, check=True,
                   env=dict(os.environ if env is None else env,
                            PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))


def setup():
    """Build a dedicated environment. Never direct installation at a system interpreter."""
    if not PY.exists():
        require(not ENV.exists() or not any(ENV.iterdir()), "Choose an empty environment directory")
        subprocess.run([sys.executable, "-m", "venv", str(ENV)], check=True)
    require((ENV / "pyvenv.cfg").is_file(), "Missing virtual environment metadata")
    run("-c", "import sys; sys.exit(sys.version_info < (3, 12) or sys.prefix == sys.base_prefix)")
    run("-m", "pip", "install", "--disable-pip-version-check", "--require-hashes",
        "--only-binary=:all:", "-r", "requirements-build.txt")
    run("-m", "pip", "check")


def lint():
    """Preserve historical layout while checking syntax, bad comparisons and undefined names."""
    run("-m", "ruff", "check", "--no-cache", "--select", "E9,F63,F7,F82", "src", "tests", "tools")


def test():
    """Run both the maintained original suite and isolated transcript regressions."""
    env = os.environ.copy()
    env.pop("ETC_TEST_EXE", None)
    run("-m", "unittest", "discover", "-s", "tests", "-v", env=env)


def check():
    """Enforce identity, release metadata, documentation, lint and behavior without rewriting files."""
    require(TITLE.lower().replace(" ", "_") == MOD, "Module and title disagree")
    for doc in ["README.md", "CHANGELOG.md", "docs/RELEASE_NOTES.md"]:
        require("v" + VERSION in (ROOT / doc).read_text(encoding="utf-8"), "Stale " + doc)
    require((ROOT / "docs/SOURCE_AND_COPYRIGHT.md").is_file(), "Missing original notices")
    run("-m", "pip", "check")
    lint()
    test()


def pe_fields():
    """Derive PE strings from the title, version and canonical ETC manifest."""
    return dict(CompanyName=INFO["ETC_ORGANIZATION_NAME"], ProductName=TITLE,
                FileDescription=TITLE + " by John H. Doolittle | Python adaptation",
                LegalCopyright="ETC maintenance only | " + INFO["ETC_COPYRIGHT_NOTICE"],
                FileVersion=VERSION, ProductVersion=VERSION, OriginalFilename=EXE,
                InternalName=MOD)


def resource():
    """Build a PyInstaller Windows VERSIONINFO structure with Unicode string resources."""
    number = tuple(map(int, VERSION.split("."))) + (0,)
    entries = ",\n".join(f"StringStruct({k!r}, {v!r})" for k, v in pe_fields().items())
    return (f"VSVersionInfo(ffi=FixedFileInfo(filevers={number},prodvers={number},"
            "mask=63,flags=0,OS=262148,fileType=1,subtype=0,date=(0,0)),"
            f"kids=[StringFileInfo([StringTable('040904B0',[{entries}])]),"
            "VarFileInfo([VarStruct('Translation',[1033,1200])])])")


def build():
    """Freeze a console program in isolation. Bundle the manifest as a read-only resource."""
    require(os.name == "nt", "Windows x64 build host required")
    run("-c", "import sys, sysconfig; sys.exit(sysconfig.get_platform() != 'win-amd64')")
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ETC freeze ") as temp:
        scratch = Path(temp)
        metadata = scratch / "version.txt"
        metadata.write_text(resource(), encoding="utf-8")
        env = dict(os.environ, PYINSTALLER_CONFIG_DIR=str(scratch / "cache"))
        run("-m", "PyInstaller", "--noconfirm", "--clean", "--noupx", "--console",
            "--log-level", "WARN", "--onefile", "--name", STEM,
            "--version-file", metadata, "--specpath", scratch, "--workpath", scratch / "work",
            "--distpath", scratch / "dist", "--add-data", str(ROOT / "etc-identity.json") + ":.",
            "--paths", ROOT / "src", SCRIPT, env=env)
        shutil.copyfile(scratch / "dist" / EXE, BUILD / EXE)
    run("tools/inspect_pe.py", BUILD / EXE)


def clean():
    """Delete only the two generated roots, refusing redirected output directories."""
    for name in ("build", "dist"):
        path = ROOT / name
        require(path.resolve() == path and not path.is_symlink() and not path.is_junction(),
                "Refusing redirected output " + str(path))
        if path.is_dir():
            shutil.rmtree(path)


def source_members():
    """Allow only maintained build inputs, project documentation and historical game materials."""
    paths = [ROOT / name for name in (
        ".gitignore", "Makefile", "etc-identity.json", "requirements-build.txt", "README.md",
        "CHANGELOG.md", "HANDOFF.md", "TODO.md", "INSTALL.md", "NOTICE.md",
        "THIRD_PARTY_NOTICES.md", f"run_{MOD}.sh", f"run_{MOD}.bat")]
    for folder, patterns in {"src": ["*.py"], "tools": ["*.py"], "tests": ["*.py", "baseline.json"],
                             "docs": ["*.md", "*.BAS", "history/*.md", "walkthroughs/*-solution.txt"],
                             "licenses": ["*.txt"]}.items():
        for pattern in patterns:
            paths.extend(sorted((ROOT / folder).glob(pattern)))
    source = {}
    for path in paths:
        require(path.resolve().is_relative_to(ROOT) and not path.is_symlink(), "Unexpected source path")
        name = path.relative_to(ROOT).as_posix()
        data = path.read_bytes()
        if name == "README.md":
            # A standalone download has no parent collection checkout.
            web = b"https://github.com/Edawen/John-H-Doolittle-Text-Adventures/blob/main/README.md"
            data = data.replace(b"../../README.md", web)
        source[BASE + "/" + name] = data
    return source


def binary_members():
    """Ship the program, player guidance and notices without solutions or development material."""
    result = {STEM + "/" + EXE: (BUILD / EXE).read_bytes()}
    for name in ("docs/PLAYER.md", "docs/RELEASE_NOTES.md", "docs/SOURCE_AND_COPYRIGHT.md",
                 "NOTICE.md", "THIRD_PARTY_NOTICES.md", "licenses/Python.txt", "licenses/PyInstaller.txt"):
        result[STEM + "/" + name] = (ROOT / name).read_bytes()
    return result


def checksum(folder, algorithm):
    """Use a stable, complete payload list. Both sidecars exclude themselves and each other."""
    lines = []
    for name in sorted(PAYLOAD):
        with (folder / name).open("rb") as stream:
            lines.append(hashlib.file_digest(stream, algorithm).hexdigest() + "  " + name + "\n")
    return "".join(lines).encode("ascii")


def package():
    """Prepare four payloads and the two ETC digest sidecars for this game only."""
    require((BUILD / EXE).is_file(), "Run make build first")
    DIST.mkdir(exist_ok=True)
    shutil.copyfile(BUILD / EXE, DIST / EXE)
    shutil.copyfile(ROOT / "docs/RELEASE_NOTES.md", DIST / NOTES)
    for name, entries in [(BINARY, binary_members()), (SOURCE, source_members())]:
        with zipfile.ZipFile(DIST / name, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for member, data in entries.items():
                archive.writestr(member, data)
    for filename, algorithm in SUMS.items():
        (DIST / filename).write_bytes(checksum(DIST, algorithm))


def verify():
    """Verify the complete asset set before running the exact player ZIP in a fresh directory."""
    require({p.name for p in DIST.iterdir()} == set(PAYLOAD) | set(SUMS), "Unexpected or missing assets")
    for filename, algorithm in SUMS.items():
        require((DIST / filename).read_bytes() == checksum(DIST, algorithm), "Mismatch in " + filename)
    require((DIST / EXE).read_bytes() == (BUILD / EXE).read_bytes(), "EXE mismatch")
    require((DIST / NOTES).read_bytes() == (ROOT / "docs/RELEASE_NOTES.md").read_bytes(), "Stale notes")
    with tempfile.TemporaryDirectory(prefix="ETC player package ") as temp:
        for name, entries in [(SOURCE, source_members()), (BINARY, binary_members())]:
            with zipfile.ZipFile(DIST / name) as archive:
                require(archive.namelist() == list(entries), "Missing, duplicate or unexpected ZIP members")
                for member, data in entries.items():
                    require(archive.read(member) == data, "Mismatched member " + member)
                if name == BINARY:
                    archive.extractall(temp)
        image = Path(temp) / STEM / EXE
        run("tools/inspect_pe.py", image)
        run("-m", "unittest", "discover", "-s", "tests", "-p", "test_sessions.py", "-v",
            env=dict(os.environ, ETC_TEST_EXE=str(image)))
        require({f.relative_to(temp).as_posix() for f in Path(temp).rglob("*") if f.is_file()}
                == set(binary_members()), "Program wrote files to its installation")
    print(f"{BASE} | SHA-512 and SHA-256, both archives and packaged transcripts verified.")
    print("Clean Windows without Python still requires independent testing.")


def main():
    """Map supported Make goals to local operations. Release does not change Git or GitHub."""
    require(sys.version_info >= (3, 12), "Use Python 3.12 or newer")
    goal = sys.argv[1]
    if goal == "help":
        print(TITLE, "v" + VERSION)
        print("make setup | run | test | lint | check | clean | build | package | verify | release")
        return
    if goal == "setup":
        return setup()
    if goal == "clean":
        return clean()
    require(PY.is_file() and (ENV / "pyvenv.cfg").is_file(), "Run make setup first")
    if goal == "run":
        return run(SCRIPT)
    if goal == "release":
        check()
        build()
        package()
        verify()
        return
    {"test": test, "lint": lint, "check": check, "build": build,
     "package": package, "verify": verify}[goal]()


if __name__ == "__main__":
    main()
