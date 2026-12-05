# Apple Enchant 1.3.0 compatibility

Validated on 2026-12-06. Only tagged releases are supported; snapshots are not included.

| Edition | Minecraft releases | Validation |
| --- | --- | --- |
| Full Fabric mod | 1.21.4–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | Compiled for each release; dedicated server startup, generated recipes, three cooking outputs and reload |
| Full Quilt mod | Same 13 releases | Dedicated server startup, three cooking outputs and reload with the matching Fabric API |
| Forge / NeoForge wrapper | Same 13 releases | Both loaders started separately for every release; three cooking outputs and reload |
| Standalone datapack | 1.21.2–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | All 15 vanilla dedicated servers: load, three cooking outputs and reload |

The Forge/NeoForge JAR is the fixed-rule datapack edition. It does not implement the full Fabric/Quilt settings, resource-pack hosting or migration switch. This distinction appears in download subtitles and changelogs.

Player-interaction checks additionally covered enchanting, exact XP cost and recovery, action-earned advancements, and consuming the special apple without its carrier's poison:

- Fabric: 1.21.4, 1.21.5, 1.21.6, 1.21.9, 1.21.11 and 26.1.
- Quilt: 1.21.4.
- Datapack: 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.8, 1.21.9, 1.21.11 and 26.1.

These are representative gameplay checks, not a claim that every client interaction was tested on every version. Generated resource packs contain the apple item model and texture with the matching resource-pack format. Declining the pack was exercised by the gameplay client.

## Limits

- No 1.3.0 release is tagged for Minecraft 1.20.5–1.21.1. Those versions lack the independent item-model component used to keep vanilla melon appearance while disabling melon brewing in this datapack design.
- The full mod is not ported to 1.21.2–1.21.3; use the standalone datapack there.
- Native full-feature Forge/NeoForge implementations are not included. Their packages use fixed rules.
- Dedicated servers are the tested mod environment. Client installation is unnecessary.
- Existing world upgrades and historical-item migration require a backup; this matrix does not test every combination of other mods.

## Reproduction

`ports/datapack.py` builds the fixed-rule packs from `datapack/template`. `ports/fabric.py` builds isolated per-version source trees. `ports/package_mods.py` emits the shared Fabric/Quilt release files. `ports/wrappers.py` packages the fixed datapacks for loaders.

`ports/test_datapacks.py` runs isolated localhost-only servers; it never opens or modifies the public test world. The harness expects downloaded server/loader caches and local Java installations. `APPLE_GAMEPLAY=1` enables the Mineflayer interaction checks in `ports/gameplay.cjs`. These scripts are development tools, not runtime dependencies.

See [machine-readable results](compatibility-results.json). A separate successful load/reload run can replace an earlier result entry without repeating gameplay; the detailed interaction logs remain in the local acceptance workspace.
