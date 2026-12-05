# Native Forge and NeoForge ports

Apple Enchant 1.3.1 (Minecraft 1.21.4+) and 1.3.2 (Minecraft 1.20.5–1.21.3) replace the older fixed-rule datapack wrappers with native server-side implementations. These builds share the Fabric implementation's ritual, cooking configuration, advancements, four-language settings, registered `aste:shattered_golden_apple` item and persistent legacy-item migration.

Vanilla clients need no mod. Item stacks, hover previews and inventory click validation use a vanilla-compatible network representation while saved items keep the registered server ID. Native item statistics remain server-side because a vanilla client has no matching statistics entry. The optional resource pack supplies the approved 16×16 texture; declining it retains the enchanted glistering-melon appearance.

## Building

First generate the per-version shared sources with `ports/fabric.py`. The native builder expects the official loader installations and Minecraft libraries used by the compatibility test harness under `APPLE_TEST_CACHE` (default `~/Downloads/mooshroom-test`). Point `APPLE_JAVA25_HOME` at a JDK 25 installation. Run:

```sh
python3 ports/native/build.py 1.21.4 forge
python3 ports/native/build.py 26.3 neoforge
```

Each build is restricted to its exact Minecraft release. Minecraft 1.20.5–1.21.x outputs target Java 21; 26.x outputs target Java 25. Loader libraries are compile-time dependencies, not redistributed inside the mod.

## Resource pack hosting

The optional pack is served on the server's existing Minecraft TCP port. No additional port needs to be opened. `config/aste-apple-resources.properties` contains:

- `enabled=true`: offer and host the optional pack.
- `public_url=`: leave blank for direct connections. A proxy or external host may require an explicit publicly reachable URL serving the same pack.

This setting is separate from the world's gameplay configuration, `aste-apple.properties`. A server restart is needed after changing resource-pack hosting settings. In-game gameplay settings apply immediately, with a recipe reload when cooking settings change.

## Validation

`ports/native_acceptance.py` starts isolated offline localhost servers, tests all three cooking outputs and reloads their data. It never operates on the public test server.

`APPLE_GAMEPLAY=1` also runs the common vanilla-protocol ritual, XP recovery and item-consumption checks. `APPLE_NATIVE_EXTENDED=1` adds resource-pack HTTP/hash verification, menu edits, validation, custom cooking outputs, migration, inventory interaction, statistics and non-OP permission checks. Mineflayer currently handles the representative 1.21.x / 26.1 clients; 26.3 is also checked with a real Minecraft client.

The full result matrix is recorded in `docs/native-compatibility-results.json` once validation is complete.

For the 1.3.2 backports, see `docs/legacy-compatibility-results.json` and `ports/backport_release.py`. Forge has no official release for Minecraft 1.20.5 or 1.21.2; use another supported loader for those versions.
