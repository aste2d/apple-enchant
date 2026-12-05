package uk.aste.apple.mixin;

import net.minecraft.world.item.crafting.BrewingInput;
import net.minecraft.world.item.crafting.BrewingRecipe;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.ShatteredAppleItem;

/** Also protects legacy melon-backed apples already stored in brewing stands. */
@Mixin(BrewingRecipe.class)
abstract class AppleBrewingMixin {
    @Inject(method = "matches(Lnet/minecraft/world/item/crafting/BrewingInput;)Z", at = @At("HEAD"), cancellable = true)
    private void aste$excludeSpecialApple(BrewingInput input, CallbackInfoReturnable<Boolean> result) {
        if (ShatteredAppleItem.isSpecialApple(input.reagent())) result.setReturnValue(false);
    }
}
