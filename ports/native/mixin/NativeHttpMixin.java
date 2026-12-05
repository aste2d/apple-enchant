package uk.aste.apple.mixin;
import io.netty.channel.ChannelHandlerContext;
import net.minecraft.network.Connection;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleResources;
@Mixin(Connection.class)
abstract class NativeHttpMixin {
 @Inject(method="channelActive",at=@At("HEAD"))
 private void apple$http(ChannelHandlerContext context,CallbackInfo ci){AppleResources.install(context.pipeline());}
}
