package uk.aste.apple.mixin;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.handshake.ClientIntentionPacket;
import net.minecraft.server.network.ServerHandshakePacketListenerImpl;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleResources;
@Mixin(ServerHandshakePacketListenerImpl.class)
abstract class NativeHandshakeMixin {
 @Shadow @Final private Connection connection;
 @Inject(method="handleIntention",at=@At("HEAD"))
 private void apple$host(ClientIntentionPacket packet,CallbackInfo ci){AppleResources.remember(connection,packet.hostName(),packet.port());}
}
