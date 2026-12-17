# Maintenance scope and standards decisions

| Area | Applied practice | Evidence |
|---|---|---|
| Build automation 1.0.0 | Root and game GNU Make interfaces, all seven applicable common goals plus help, build, package and verify | [Build guide](BUILD.md), ten Makefiles |
| Python baseline | Python 3.12 or later, Windows wheel hashes, virtual environments, no game dependencies beyond the standard library | Per-game `requirements-build.txt` and `tools/task.py` |
| Identification 1.3 | Project identity files supply the organization and notice. The continuous console has opening credits and a closing footer. Windows resources limit the ETC claim to maintenance. | `etc-identity.json`, per-game runtime and PE inspection |
| Storage 2.0.0 and configuration 1.0.0 | Per-user roaming data, no writes beside the executable. No configurable settings need a TOML file. The JSON files are saved games. | [System map](ARCHITECTURE.md) and disposable tests |
| Versioning 1.0.0 | A maintenance patch per title for packaging, profile compatibility and documentation. Existing puzzle rules, commands, solution and save format stay compatible. The previous save requires a one-time copy. | [Changelog](../CHANGELOG.md) and game version constants |
| Integrity 1.0.0 | All four payloads covered by separate SHA256SUMS.txt and SHA512SUMS.txt files. Both exclude the two manifests. An independent SHA-512 ledger covers all six files. | `make verify`, [installation](../INSTALL.md) and release evidence |
| Documentation and audit | Original comments, provenance, exact BASIC sources, per-game guides, automated tests, project map and scoped coverage review | [Coverage](COVERAGE.csv), [test plan](TESTING.md), [handoff](../HANDOFF.md) |
| Release guidance 2.0.0 | Individual private Windows prereleases, unsigned portable executables, explicit owner validation and rights review pending | [Results](QUALIFICATION.md), [rights](../NOTICE.md) |

The games are console interactive fiction. No arcade high-score service, autoplay mode, graphics, classroom reporting or persistent debug logging was added. The existing game-specific score and turn behavior stays within each original game. There is no installer, registry schema or background service.

The coverage review records structural inspection and test execution. It is not a claim that every puzzle branch or every possible input was exercised. The project uses Python documentation conventions. C and C++ documentation profiles do not govern this code.
