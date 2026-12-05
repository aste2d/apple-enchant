# Apple Enchant compatibility

Validated on 2026-12-06. Only tagged releases are supported; snapshots are not included.

| Edition | Minecraft releases | Validation |
| --- | --- | --- |
| Full Fabric / Quilt mod | 1.20.1, 1.20.5–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | Per-release build, dedicated-server startup, three cooking outputs and reload |
| Full Forge mod | Same releases except 1.20.5 and 1.21.2 | Those two Minecraft versions have no official Forge release |
| Full NeoForge mod | 1.20.5–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | Per-release build, dedicated-server startup, three cooking outputs and reload |
| Standalone datapack | 1.20.5–1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3 | Per-release vanilla server load, three cooking outputs and reload |

**1.3.2** supplies the previously missing 1.20.5–1.21.3 full mods and updates their datapacks. For 1.21.4 and later, the full Fabric / Quilt mod and datapack remain 1.3.0; native Forge / NeoForge remains 1.3.1. These editions have the same 1.3.x gameplay features. Older Forge / NeoForge 1.3.0 packages were fixed-rule datapack wrappers, not full mods.

The **1.20.5–1.21.1 datapack** deliberately retains the enchanted glistering-melon appearance and its vanilla brewing use, as approved by the author. The full mod has a registered server-side item and prevents that brewing use on every supported version. A datapack limitation is not a limitation of the full mod.

Player-interaction checks additionally covered enchanting, exact XP cost and recovery, action-earned advancements, and consuming the special apple without its carrier's poison:

- Fabric: 1.21.4, 1.21.5, 1.21.6, 1.21.9, 1.21.11 and 26.1.
- Quilt: 1.21.4.
- Datapack: 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.8, 1.21.9, 1.21.11 and 26.1.

These are representative gameplay checks, not a claim that every client interaction was tested on every version. Generated resource packs contain the apple item model and texture with the matching resource-pack format. Declining the pack was exercised by the gameplay client.

## Limits

- Minecraft 1.20.1 is supported by full Fabric / Quilt and Forge mods in 1.3.3. Minecraft 1.20.2–1.20.4 and versions before 1.20.1 are not covered.
- No 1.20.1 datapack is supplied: the NBT-era datapack cannot retain the edible glistering-melon behavior. The author chose full mods only for 1.20.1.
- Forge has no official 1.20.5 or 1.21.2 build. NeoForge, Fabric, Quilt and datapack alternatives are available for both.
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

## 1.3.2 legacy-version verification

The six added Minecraft releases are 1.20.5, 1.20.6, 1.21, 1.21.1, 1.21.2 and 1.21.3. They produce 22 downloadable files: six shared Fabric / Quilt mods, four Forge mods, six NeoForge mods and six standalone datapacks.

All 28 available loader/version combinations passed startup, the three default cooking outputs and reload. Every Fabric, Quilt and datapack combination also passed the vanilla-protocol enchanting, exact XP spending/recovery, action-earned advancement and special-apple consumption checks. Extended native checks passed on Forge 1.20.6, 1.21 and 1.21.3, and NeoForge 1.21.3; these include settings, migration, resource-pack HTTP/hash validation and non-OP permissions.

The generated Fabric packs were inspected for each release: pack formats 32, 34 and 42, the correct old-style model paths/overrides, and the approved texture bytes. The native ports use matching old-style resource-pack models. The test client's stale recipe serializer IDs, food-effect codecs and 1.21.3 custom-model-data codec were corrected against vanilla bytecode; these corrections belong to the test harness, not the shipped mod.

No claim is made that every mod combination or visual client has been tested. See [legacy results](legacy-compatibility-results.json) and [1.3.2 files and hashes](release-manifest-1.3.2.json).

Build the individual ports with the existing scripts, run `ports/native_acceptance.py` against isolated loader caches, then run `python3 ports/backport_release.py /path/to/legacy-tests`. Promotion refuses failed checks and changed mod artifacts; it updates release metadata and the current license text, preserving the tested compiled classes and gameplay resources.

## 1.3.3: Minecraft 1.20.1

Two full-mod artifacts cover Fabric / Quilt and Forge. All three loaders passed dedicated-server tests on Java 17 with a vanilla-protocol client that did not install Apple Enchant.

Checks cover enchanting, exact XP spending and recovery, action-earned advancements, special-apple consumption and enchantment glint, both settings pages, all four menu languages, custom cooking outputs/times/XP, invalid inputs, non-OP permissions, vanilla statistics, and migration in inventories and chests with counts and unrelated NBT preserved. Forge's extra item registry reference is updated during migration.

The optional resource pack downloads over the existing Minecraft TCP port; its SHA-1 and approved texture/model are checked. The Fabric / Quilt port hosts Polymer's combined resource pack instead of the old AutoHost default localhost address. A custom public URL can be configured for proxies. Clients declining the pack keep the enchanted glistering-melon appearance.

The Forge artifact is compiled against official mappings, reobfuscated for the 1.20.1 runtime and includes a Mixin refmap. It is not a datapack wrapper. These are automated protocol/asset tests, not a claim that a visual client or every other mod combination was tested on 1.20.1.

See [1.20.1 results](compatibility-1.20.1.json), [1.3.3 manifest](release-manifest-1.3.3.json), and [build instructions](../ports/v1201/README.md).
