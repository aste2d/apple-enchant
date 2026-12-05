package uk.aste.apple.mixin;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.NativeItems;
@Mixin(FriendlyByteBuf.class)
abstract class NativeBufferMixin {
 @ModifyVariable(method="writeItem",at=@At("HEAD"),argsOnly=true)
 private ItemStack apple$write(ItemStack s){return NativeItems.wire(s);}
 @ModifyVariable(method="writeItemStack",at=@At("HEAD"),argsOnly=true,remap=false)
 private ItemStack apple$writeForge(ItemStack s){return NativeItems.wire(s);}
 @Inject(method="readItem",at=@At("RETURN"),cancellable=true)
 private void apple$read(CallbackInfoReturnable<ItemStack> cir){cir.setReturnValue(NativeItems.server(cir.getReturnValue()));}
}
