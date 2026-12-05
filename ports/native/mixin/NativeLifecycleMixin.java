package uk.aste.apple.mixin;
import net.minecraft.server.MinecraftServer;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.*;
@Mixin(MinecraftServer.class)
abstract class NativeLifecycleMixin {
    @Unique private boolean apple$started;
    @Inject(method="tickServer",at=@At("HEAD"))
    private void apple$tick(CallbackInfo ci) {
        var server=(MinecraftServer)(Object)this;
        if(!apple$started) {apple$started=true;AppleEnchant.load(server);AppleEnchant.reload(server,null,null);}
        AppleEnchant.progress.keySet().removeIf(id->server.getPlayerList().getPlayer(id)==null);
        if(!AppleEnchant.enabled("ritual")){AppleEnchant.progress.clear();return;}
        for(var p:server.getPlayerList().getPlayers())AppleEnchant.tick(p);
    }
    @Inject(method="stopServer",at=@At("HEAD"))
    private void apple$stop(CallbackInfo ci){ShatteredAppleItem.migrationEnabled=false;AppleEnchant.progress.clear();}
}
