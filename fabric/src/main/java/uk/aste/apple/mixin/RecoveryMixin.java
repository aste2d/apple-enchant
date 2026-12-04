package uk.aste.apple.mixin;

import java.util.List;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.crafting.AbstractCookingRecipe;
import net.minecraft.world.item.crafting.RecipeHolder;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleEnchant;

@Mixin(ServerPlayer.class)
abstract class RecoveryMixin {
    // Vanilla calls this for each banked recipe after the furnace releases its XP.
    @Inject(method="triggerRecipeCrafted", at=@At("TAIL"))
    private void aste$recover(RecipeHolder<?> recipe, List<ItemStack> ingredients, CallbackInfo ci) {
        if (recipe.value() instanceof AbstractCookingRecipe cooking && cooking.experience() > 0
                && AppleEnchant.isRecoveryRecipe(recipe.id().identifier())) {
            var player=(ServerPlayer)(Object)this;
            var ritual=player.level().getServer().getAdvancements().get(net.minecraft.resources.Identifier.parse("aste:apple_enchant/ritual"));
            if (ritual!=null && player.getAdvancements().getOrStartProgress(ritual).isDone())
                AppleEnchant.grant(player,"take_xp_back");
        }
    }
}
