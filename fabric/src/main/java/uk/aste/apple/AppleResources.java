package uk.aste.apple;

import eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import net.fabricmc.loader.api.FabricLoader;

final class AppleResources {
    private AppleResources() {}

    static void initialize() {
        PolymerResourcePackUtils.addModAssets("apple_enchant");
        // AutoHost reads its config when the server starts. Opt new installations in;
        // preserve an existing administrator's hosting configuration.
        var path = FabricLoader.getInstance().getConfigDir().resolve("polymer/auto-host.json");
        try {
            if (!Files.exists(path)) {
                Files.createDirectories(path.getParent());
                Files.writeString(path, "{\"enabled\":true,\"required\":false}\n");
            }
        } catch (IOException error) {
            throw new UncheckedIOException("Could not initialize Apple Enchant resource pack hosting", error);
        }
    }
}
