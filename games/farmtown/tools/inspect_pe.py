"""Audit the final Windows image using the pinned pefile parser. Edward Teach Computing, 2026."""
from pathlib import Path
import sys

import pefile
from task import pe_fields, require, VERSION


def inspect(path):
    """Require an AMD64 console binary with the intended version and full credit."""
    with pefile.PE(str(path)) as image:
        require(image.FILE_HEADER.Machine == 0x8664 and image.OPTIONAL_HEADER.Subsystem == 3,
                "Expected a Windows AMD64 console executable")
        fixed = image.VS_FIXEDFILEINFO[0]
        major, minor, patch = map(int, VERSION.split("."))
        require(fixed.FileVersionMS == major << 16 | minor and fixed.FileVersionLS == patch << 16,
                "Incorrect version resource")
        for field in image.FileInfo[0]:
            if hasattr(field, "StringTable"):
                values = {k.decode(): v.decode() for k, v in field.StringTable[0].entries.items()}
                require(values == pe_fields(), "Incorrect Windows metadata")
                print("Windows x64 console and metadata verified:", path.name)
                return
        raise SystemExit("Missing Windows string resources")


if __name__ == "__main__":
    inspect(Path(sys.argv[1]))
