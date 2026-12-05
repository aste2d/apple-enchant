package uk.aste.apple.mixin;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.item.*;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.ShatteredAppleItem;
@Mixin(ItemStack.class)
abstract class AppleMigrationMixin {
 @Shadow @Final @Mutable private Item item;
 @Shadow private CompoundTag tag;
 @Unique private boolean aste$migrating;
 @Inject(method={"getItem","getTag"},at=@At("HEAD"))
 private void aste$migrate(CallbackInfoReturnable<?> cir){
  if(aste$migrating || item==null || tag==null || !ShatteredAppleItem.migrationEnabled || !ShatteredAppleItem.isLegacyCarrier(item))return;
  aste$migrating=true;
  try{var next=ShatteredAppleItem.migrateStack((ItemStack)(Object)this,item);if(next!=null){item=next.getItem();tag=next.getTag();}}
  finally{aste$migrating=false;}
 }
}
