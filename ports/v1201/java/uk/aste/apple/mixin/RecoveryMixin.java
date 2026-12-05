package uk.aste.apple.mixin;
import net.minecraft.world.level.block.entity.AbstractFurnaceBlockEntity;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.crafting.AbstractCookingRecipe;
import it.unimi.dsi.fastutil.objects.Object2IntOpenHashMap;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleEnchant;
@Mixin(AbstractFurnaceBlockEntity.class)
abstract class RecoveryMixin {
 @Shadow @Final private Object2IntOpenHashMap<ResourceLocation> recipesUsed;
 @Inject(method="awardUsedRecipesAndPopExperience",at=@At("HEAD"))
 private void apple$recover(ServerPlayer p,CallbackInfo ci){
  var a=p.serverLevel().getServer().getAdvancements().getAdvancement(new ResourceLocation("aste:apple_enchant/ritual"));
  if(a==null || !p.getAdvancements().getOrStartProgress(a).isDone())return;
  for(var e:recipesUsed.object2IntEntrySet())if(e.getIntValue()>0 && AppleEnchant.isRecoveryRecipe(e.getKey())){
   var recipe=p.serverLevel().getRecipeManager().byKey(e.getKey()).orElse(null);
   if(recipe instanceof AbstractCookingRecipe c && c.getExperience()>0){AppleEnchant.grant(p,"take_xp_back");break;}
  }
 }
}
