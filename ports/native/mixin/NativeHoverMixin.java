package uk.aste.apple.mixin;
import net.minecraft.network.chat.HoverEvent;
import net.minecraft.world.item.ItemStackTemplate;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import uk.aste.apple.NativeItems;
@Mixin(HoverEvent.ShowItem.class)
abstract class NativeHoverMixin {
 @ModifyVariable(method="<init>",at=@At("HEAD"),argsOnly=true)
 private static ItemStackTemplate apple$hover(ItemStackTemplate item) {
  NativeItems.begin();try{return ItemStackTemplate.fromNonEmptyStack(NativeItems.wire(item.create()));}finally{NativeItems.end();}
 }
}
