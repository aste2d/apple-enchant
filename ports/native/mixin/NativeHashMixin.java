package uk.aste.apple.mixin;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import net.minecraft.network.HashedPatchMap;
import uk.aste.apple.NativeItems;
@Mixin(net.minecraft.network.HashedStack.ActualItem.class)
abstract class NativeHashMixin {
    @Inject(method="matches",at=@At("HEAD"),cancellable=true)
    private void apple$clientView(ItemStack stack, HashedPatchMap.HashGenerator hashes, CallbackInfoReturnable<Boolean> cir) {
        if(NativeItems.encoding() || !NativeItems.nativeItem(stack))return;
        NativeItems.begin();try{cir.setReturnValue(((net.minecraft.network.HashedStack.ActualItem)(Object)this).matches(NativeItems.wire(stack),hashes));}finally{NativeItems.end();}
    }
}
