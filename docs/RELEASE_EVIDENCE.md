# Private release verification · 2026-12-16

[Back to the collection](../README.md) · [Download ledger](RELEASE_ASSETS.csv) · [Host test evidence](QUALIFICATION.md)

The repository was confirmed private before upload and again after publication. The nine annotated tags resolve to `6091278320a17e9a05a24f2b4c5e509ecf24caa0`. Each title has a separate GitHub prerelease. The later evidence commit changes documentation only.

| Private release | Annotated tag | Verified assets | Payload manifests | Bytes |
|---|---|---:|---|---:|
| [Boardwalk](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/boardwalk-v1.0.4) | `boardwalk-v1.0.4` | 6/6 | Both passed | 16,231,136 |
| [Cave of the Troll](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/cave-of-the-troll-v1.0.1) | `cave-of-the-troll-v1.0.1` | 6/6 | Both passed | 16,191,195 |
| [Cursed Castle](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/cursed-castle-v1.0.1) | `cursed-castle-v1.0.1` | 6/6 | Both passed | 16,195,666 |
| [Farmtown](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/farmtown-v1.0.1) | `farmtown-v1.0.1` | 6/6 | Both passed | 16,204,981 |
| [Hangtown](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/hangtown-v1.0.1) | `hangtown-v1.0.1` | 6/6 | Both passed | 16,210,231 |
| [Midnight Emergency](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/midnight-emergency-v1.0.1) | `midnight-emergency-v1.0.1` | 6/6 | Both passed | 16,198,808 |
| [Pirate Island](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/pirate-island-v1.0.1) | `pirate-island-v1.0.1` | 6/6 | Both passed | 16,202,410 |
| [Toyland](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/toyland-v1.0.1) | `toyland-v1.0.1` | 6/6 | Both passed | 16,194,727 |
| [Uptown](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/uptown-v1.0.1) | `uptown-v1.0.1` | 6/6 | Both passed | 16,215,593 |

All 54 assets, totaling 145,844,747 bytes, were checked as drafts and downloaded again from the published private prereleases. Every downloaded file matched the local SHA-512 record and the GitHub-reported SHA-256 digest. Each title's SHA256SUMS.txt and SHA512SUMS.txt verified the same four payloads. The independent CSV includes the two checksum files themselves. It records individual byte counts, asset and release IDs and both hashes.

The intended Windows image includes the Python runtime, a local identity resource and the game entry point. Inspection found no article PDF, archive shortcut, BASIC file or solution in the frozen program. The source package retains the original BASIC source. The collection does not supply rights to redistribute these works.

## Remaining validation

The releases are private prereleases. Complete the [independent Windows checklist](TESTING.md#owner-assisted-windows-validation) before considering promotion. A clean Windows system without Python was unavailable during this run. The executables are unsigned. Review applicable rights and runtime notices, including the Python distribution's dependent libraries, before any wider distribution.
