# Minecraft 1.20.1 full mods

This adapter retains the shared ritual and four-language menu, with NBT-era item registration, migration, recipes, advancements and resource-pack transport. It publishes full Fabric / Quilt and Forge mods; there is no 1.20.1 datapack.

Generate/build Fabric with `python3 ports/fabric.py 1.20.1`, then package it with `python3 ports/package_mods.py 1.20.1`. Forge uses the generated shared sources: `python3 ports/v1201/forge.py`. ForgeGradle builds against official mappings and reobfuscates the output for SRG runtime names, including the Mixin refmap. Set `APPLE_JAVA17_HOME` and `APPLE_JAVA21_HOME` to local JDKs; the Gradle runner uses Java 21, while the published mod targets Java 17.

The acceptance harness requires official loader caches and Java 17. Run `APPLE_GAMEPLAY=1 APPLE_NATIVE_EXTENDED=1 python3 ports/native_acceptance.py fabric:1.20.1 quilt:1.20.1 forge:1.20.1` against an isolated `APPLE_NATIVE_TEST_ROOT`. This tests all settings, four languages, native identity, migration and resource-pack HTTP/hash in addition to the shared gameplay checks.

After successful tests, `python3 ports/v1201/package.py /path/to/test-root` creates the 1.3.3 release manifest and test record. It refuses failures and mod artifacts that differ from those tested. The Fabric/Quilt version metadata is promoted without changing compiled gameplay.

The optional pack uses the Minecraft server port. `config/aste-apple-resources.properties` supports `enabled` and `public_url` for proxy setups. Fabric / Quilt hosts Polymer's combined pack, preserving its requested model allocation; Forge builds a pack for its native item. No client mod is required.
