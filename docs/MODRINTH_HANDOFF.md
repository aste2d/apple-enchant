# Modrinth publishing record

The author authorized direct Modrinth synchronization. The 26 native 1.3.1 files, 22 legacy-version 1.3.2 files and two 1.20.1 full-mod files (1.3.3) have been published and their hashes and tags read back. See [published version IDs](modrinth-published.json).

## Description and screenshots

Use the current `README.md` body. Keep the approved logo, header and banner. Update the three cooking screenshots in the recovery section; do not replace the main artwork or gallery cover.

- `docs/images/xp-recovery-furnace.png`
- `docs/images/xp-recovery-smoker.png`
- `docs/images/xp-recovery-blast-furnace.png`

These are real 26.3 captures with BSL, dark UI, AppleSkin and Vanilla Tweaks Golden Carrot Hunger Bar. English, Simplified Chinese, Traditional Chinese and Japanese READMEs are updated. There is no contents section; technical details are collapsed below gameplay and the author's note. The author's note has no signature. The License footer states All Rights Reserved and permits any modpack. Afdian links point to `https://afdian.com/a/aste2d`.

For the Modrinth body, convert relative `LICENSE` links to the GitHub URL and prefer immutable commit URLs for changed images to avoid stale caches.

## Native releases

The 26 native JARs are available in GitHub release `v1.3.1-native`. Their exact filenames, loader tags, Minecraft tags, version numbers and SHA-512 hashes are in `docs/release-manifest-1.3.1.json`.

Publish each JAR only for its listed loader and exact Minecraft release. These are full native implementations, not datapack wrappers. No Fabric API dependency is needed for Forge / NeoForge. They are server-side mods; the client mod is not required. The optional resource pack is offered by the server.

Keep the current 1.3.0 Fabric / Quilt and datapack releases. Older Forge / NeoForge 1.3.0 wrappers should be clearly identified as legacy so users choose the new native release. Do not relabel a wrapper as a native mod or change an old file's compatibility tags to imply new functionality.

Read back the published versions, tags, descriptions and file hashes. `docs/native-compatibility-results.json` records the validation performed before the GitHub release.

## 1.3.2: previously missing older versions

The 22 files are published from GitHub release `v1.3.2-legacy` using `docs/release-manifest-1.3.2.json`. This fills Minecraft 1.20.5–1.21.3 with current gameplay instead of the old 1.0.x downloads. The JARs are full mods with settings, native item identity, optional texture packs and item migration, not datapack wrappers.

- Fabric / Quilt: six files; require the matching Fabric API. Client installation is not required.
- NeoForge: six files; no Fabric API dependency.
- Forge: four files. Do not tag 1.20.5 or 1.21.2; official Forge does not exist for them.
- Datapack: six files, fixed settings. For 1.20.5–1.21.1, explicitly state that the enchanted glistering-melon appearance is preserved and the special apple can still be brewed. The author approved that tradeoff. Full mods prevent this brewing use.

Prefer these files when filtering downloads for the corresponding older Minecraft versions; keep historical downloads unchanged. Do not relabel old 1.0.x wrappers. Other 1.21.4+ releases remain unchanged. Match SHA-512 checksums after upload and check that the version-filtered download page offers 1.3.2.

The four READMEs now link to Modrinth and GitHub. The older-datapack brewing limitation remains documented.

## 1.3.3: Minecraft 1.20.1

Two published files cover full Fabric / Quilt and full Forge. Use `docs/release-manifest-1.3.3.json` for exact files and hashes. The author explicitly chose not to publish a 1.20.1 datapack. Do not add datapack or NeoForge tags to these files. Java 17 is required; Fabric / Quilt additionally requires the matching Fabric API.
