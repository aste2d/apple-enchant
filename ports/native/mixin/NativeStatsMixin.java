package uk.aste.apple.mixin;

import it.unimi.dsi.fastutil.objects.Object2IntMap;
import it.unimi.dsi.fastutil.objects.Object2IntOpenHashMap;
import net.minecraft.network.protocol.game.ClientboundAwardStatsPacket;
import net.minecraft.stats.Stat;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import uk.aste.apple.ShatteredAppleItem;

/** Keep native item statistics on the server; vanilla has no entry for this ID. */
@Mixin(ClientboundAwardStatsPacket.class)
abstract class NativeStatsMixin {
    @ModifyVariable(method="<init>(Lit/unimi/dsi/fastutil/objects/Object2IntMap;)V",at=@At("HEAD"),argsOnly=true)
    private static Object2IntMap<Stat<?>> apple$knownStats(Object2IntMap<Stat<?>> stats) {
        var result = new Object2IntOpenHashMap<Stat<?>>();
        for (var entry : stats.object2IntEntrySet()) {
            if (entry.getKey().getValue() != ShatteredAppleItem.ITEM)
                result.put(entry.getKey(), entry.getIntValue());
        }
        return result;
    }
}
