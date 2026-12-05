package uk.aste.apple.mixin;
import net.minecraft.network.Connection;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.CommonListenerCookie;
import net.minecraft.server.players.PlayerList;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleResources;
@Mixin(PlayerList.class)
abstract class NativeJoinMixin {
 @Inject(method="placeNewPlayer",at=@At("TAIL"))
 private void apple$offer(Connection connection,ServerPlayer player,CommonListenerCookie cookie,CallbackInfo ci){AppleResources.offer(connection,player);}
}
