# Apple Enchant compatibility

Validated on 2026-12-06. Only tagged releases are supported; snapshots are not included.

| Edition | Minecraft releases | Validation |
| --- | --- | --- |
| Full Fabric mod | 1.21.4–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | Compiled for each release; dedicated server startup, generated recipes, three cooking outputs and reload |
| Full Quilt mod | Same 13 releases | Dedicated server startup, three cooking outputs and reload with the matching Fabric API |
| Full Forge / NeoForge mod (1.3.1) | Same 13 releases | 26 native builds; each loader started separately for every release, three cooking outputs and reload |
| Standalone datapack | 1.21.2–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | All 15 vanilla dedicated servers: load, three cooking outputs and reload |

Forge / NeoForge **1.3.1** is a native implementation with the full settings, optional custom-texture resource pack and persistent migration. The older 1.3.0 Forge / NeoForge files were fixed-rule datapack wrappers; they remain historical downloads. Fabric / Quilt and standalone datapack releases remain at 1.3.0.

Player-interaction checks additionally covered enchanting, exact XP cost and recovery, action-earned advancements, and consuming the special apple without its carrier's poison:

- Fabric: 1.21.4, 1.21.5, 1.21.6, 1.21.9, 1.21.11 and 26.1.
- Quilt: 1.21.4.
- Datapack: 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.8, 1.21.9, 1.21.11 and 26.1.

These are representative gameplay checks, not a claim that every client interaction was tested on every version. Generated resource packs contain the apple item model and texture with the matching resource-pack format. Declining the pack was exercised by the gameplay client.

## Limits

- No 1.3.0 release is tagged for Minecraft 1.20.5–1.21.1. Those versions lack the independent item-model component used to keep vanilla melon appearance while disabling melon brewing in this datapack design.
- The full mod is not ported to 1.21.2–1.21.3; use the standalone datapack there.
- Dedicated servers are the tested mod environment. Client installation is unnecessary.
- Existing world upgrades and historical-item migration require a backup; this matrix does not test every combination of other mods.

## Reproduction

`ports/datapack.py` builds the fixed-rule packs from `datapack/template`. `ports/fabric.py` builds isolated per-version source trees. `ports/package_mods.py` emits the shared Fabric/Quilt release files. `ports/wrappers.py` packages the fixed datapacks for loaders.

`ports/test_datapacks.py` runs isolated localhost-only servers; it never opens or modifies the public test world. The harness expects downloaded server/loader caches and local Java installations. `APPLE_GAMEPLAY=1` enables the Mineflayer interaction checks in `ports/gameplay.cjs`. These scripts are development tools, not runtime dependencies.

See [machine-readable results](compatibility-results.json). A separate successful load/reload run can replace an earlier result entry without repeating gameplay; the detailed interaction logs remain in the local acceptance workspace.

## Native Forge / NeoForge checks

All 26 native release files compiled and passed dedicated-server startup, all three default cooking outputs, and data reload. Their resource textures match the approved source texture byte-for-byte.

Additional interaction tests passed on Forge 1.21.4 and NeoForge 26.1:

- A vanilla-protocol client joins without the mod, declines the optional resource pack, enchants an apple, spends exactly 1,395 XP and recovers exactly 1,395 XP from the furnace.
- The special apple is edible, applies Resistance and does not apply the carrier’s poison. Vanilla statistics can be requested after eating it.
- Both settings pages open. XP/level/speed/toggle edits apply, invalid values are rejected, and all three cooking stations accept custom outputs, times, XP values and enable/disable changes.
- Resource-pack HTTP download matches the offered SHA-1.
- Legacy items in inventories and chests migrate to the native ID with counts and unrelated custom data preserved; ordinary melon slices are unchanged. Inventory interactions preserve native item identity.
- A separate non-OP client cannot edit the settings.

A real Minecraft 26.3 client also joined the NeoForge server, accepted the resource pack, and displayed all three cooking menus and native-item hover previews. The client used only visual/capture helpers, including AppleSkin, Iris/BSL and dark UI; it did not install Apple Enchant.

These representative client checks do not claim every client interaction was replayed on all 26 builds. See [native results](native-compatibility-results.json), [release checksums](release-manifest-1.3.1.json), and [native build instructions](../ports/native/README.md).
