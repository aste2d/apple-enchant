package uk.aste.apple.mixin;
import net.minecraft.core.component.DataComponentPatch;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.NativeItems;

@Mixin(ItemStack.class)
abstract class NativeStackCodecMixin {
    @Inject(method="createOptionalStreamCodec",at=@At("RETURN"),cancellable=true)
    private static void apple$codec(StreamCodec<RegistryFriendlyByteBuf,DataComponentPatch> patch,
            CallbackInfoReturnable<StreamCodec<RegistryFriendlyByteBuf,ItemStack>> cir) {
        var delegate=cir.getReturnValue();
        cir.setReturnValue(new StreamCodec<>() {
            public ItemStack decode(RegistryFriendlyByteBuf buf) { return NativeItems.server(delegate.decode(buf)); }
            public void encode(RegistryFriendlyByteBuf buf,ItemStack stack) {
                NativeItems.begin();try { delegate.encode(buf,NativeItems.wire(stack)); } finally { NativeItems.end(); }
            }
        });
    }
}
