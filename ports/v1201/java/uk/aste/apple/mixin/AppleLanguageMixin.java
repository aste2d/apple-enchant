package uk.aste.apple.mixin;
import net.minecraft.server.network.ServerGamePacketListenerImpl;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.network.protocol.game.ServerboundClientInformationPacket;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleLanguage;
@Mixin(ServerGamePacketListenerImpl.class)
abstract class AppleLanguageMixin {
 @Shadow public ServerPlayer player;
 @Inject(method="handleClientInformation",at=@At("TAIL"))
 private void apple$language(ServerboundClientInformationPacket packet,CallbackInfo ci){AppleLanguage.set(player,packet.language());}
}
