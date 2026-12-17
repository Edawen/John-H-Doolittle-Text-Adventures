# Collection handoff

The collection has nine independently buildable games and one Windows x64 packaging profile. [Start with the catalog](README.md), [build instructions](docs/BUILD.md) and [qualification evidence](docs/QUALIFICATION.md). See [development resumption](RESUME_DEVELOPMENT.md) and [owner decisions](TODO.md) before changing releases.

## Compatibility and rollback

Keep the original Turbo BASIC sources, attribution, game-specific data and historical docs. The eight matching engines remain independent. Boardwalk has its own implementation. The original port baseline is commit `c98590b191abdc41219504c4774d8f10b7dac544`. A developer can inspect it in a separate checkout without overwriting work. Use a known good release in another directory and a backup of the player's JSON slot for rollback.

Version authority is the game module's `VERSION`. Tags follow `<slug>-v<version>`. Keep published payloads and both checksum files together indefinitely. A correction requires a newly authorized version. Do not move tags or replace historical assets.

## Verified private releases

All nine private prereleases and 54 downloadable assets passed [download verification](docs/RELEASE_EVIDENCE.md). Use the [per-file hashes](docs/RELEASE_ASSETS.csv) to identify the exact builds for independent Windows testing.

## Scope

Private testing only. The catalog and release notes distinguish host validation from confirmation on a clean Windows PC without Python. The author article stays outside source history. All rights decisions remain with the owner.
