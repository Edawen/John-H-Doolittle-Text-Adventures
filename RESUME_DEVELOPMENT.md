# Resuming work

Start with the [verified release ledger](docs/RELEASE_EVIDENCE.md) and [download hashes](docs/RELEASE_ASSETS.csv).

1. Confirm access to the private collection, inspect `git status --short --branch` and `git log -5 --oneline`, and preserve any local changes.
2. Read [handoff](HANDOFF.md), [open items](TODO.md) and the selected game's change history. Use the [game index](README.md#master-game-index).
3. Follow the [build guide](docs/BUILD.md). Run `make setup`, `make check` and `make run GAME=boardwalk`. Choose another slug as needed.
4. Before changing an engine, compare behavior with the independent original fixtures. Preserve all nine implementations and keep the player's slot outside tests.
5. For an authorized maintenance batch, update the affected game version, current docs, catalog and changelog together. Review the diff, verify source archives independently and use `make release GAME=<slug>`. Record failed and skipped checks with the successful ones.
6. Confirm the authorized destination and private visibility before any transfer. Bind a new annotated tag to the reviewed commit. Compare all uploaded assets with the qualified originals using SHA-512 and validate both published manifests. Confirm every release link before closing the handoff.

A local Make target never publishes. Public visibility and outside distribution require separate owner action.
