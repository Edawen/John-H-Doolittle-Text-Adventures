# Boardwalk

[All nine adventures](../../README.md) · [About the Author and His Research](../../README.md#about-the-author-and-his-research) · [Private release v1.0.4](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/boardwalk-v1.0.4)

A poetry prize sends a surfer to the boardwalk for a day of rides and unexpected obstacles.

**Original game and Turbo BASIC source by John H. Doolittle.** This is the supplied Python adaptation with Windows distribution, storage maintenance and regression testing by Edward Teach Computing. The source materials establish no general redistribution license. See [original provenance](docs/SOURCE_AND_COPYRIGHT.md) and [rights](NOTICE.md).

## Play

On Windows x64, verify and extract `boardwalk-v1.0.4-Windows-x64.zip`. Open `boardwalk-v1.0.4-Windows-x64.exe` in the extracted folder. No Python installation or ETC services are needed. [Player guide](docs/PLAYER.md) · [Install and verify](INSTALL.md)

## Develop

Use Python 3.12+ and GNU Make in this game directory. Run `make setup`, `make check`, `make run` and `make release`. To play the source directly, run `py -3.12 src\boardwalk.py`. The [build guide](docs/BUILD.md) explains each target.

[Python entry point](src/boardwalk.py) · [Testing](docs/TESTING.md) · [Release notes](docs/RELEASE_NOTES.md) · [Change history](CHANGELOG.md) · [Handoff](HANDOFF.md) · [Open work](TODO.md)

Boardwalk uses its own game loop and state implementation.

The Windows package is a private prerelease. Automated qualification covers the development host. Independent Windows testing without Python remains open.
