# Modrinth synchronization handoff

The user requested that another agent synchronize Modrinth. This chat updates GitHub only.

## Description and screenshots

Use the current `README.md` body. Keep the approved logo, header and banner. Update the three cooking screenshots in the recovery section; do not replace the main artwork or gallery cover.

- `docs/images/xp-recovery-furnace.png`
- `docs/images/xp-recovery-smoker.png`
- `docs/images/xp-recovery-blast-furnace.png`

These are real 26.3 captures with BSL, dark UI, AppleSkin and Vanilla Tweaks Golden Carrot Hunger Bar. English, Simplified Chinese, Traditional Chinese and Japanese READMEs are updated. There is no contents section; technical details are collapsed below gameplay and the author's note. The author's note has no signature. The License footer states All Rights Reserved and permits any modpack. Afdian links point to `https://afdian.com/a/aste2d`.

For the Modrinth body, convert relative `LICENSE` links to the GitHub URL and prefer immutable commit URLs for changed images to avoid stale caches.

## Native releases

Download the 26 native JARs from GitHub release `v1.3.1-native`. Their exact filenames, loader tags, Minecraft tags, version numbers and SHA-512 hashes are in `docs/release-manifest-1.3.1.json`.

Publish each JAR only for its listed loader and exact Minecraft release. These are full native implementations, not datapack wrappers. No Fabric API dependency is needed for Forge / NeoForge. They are server-side mods; the client mod is not required. The optional resource pack is offered by the server.

Keep the current 1.3.0 Fabric / Quilt and datapack releases. Older Forge / NeoForge 1.3.0 wrappers should be clearly identified as legacy so users choose the new native release. Do not relabel a wrapper as a native mod or change an old file's compatibility tags to imply new functionality.

Read back the published versions, tags, descriptions and file hashes. `docs/native-compatibility-results.json` records the validation performed before the GitHub release.
