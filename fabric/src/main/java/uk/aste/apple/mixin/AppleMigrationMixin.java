package uk.aste.apple.mixin;

import net.minecraft.core.Holder;
import net.minecraft.core.component.PatchedDataComponentMap;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.ShatteredAppleItem;

/** Migrates stacks wherever they are accessed, including nested and unloaded storage when read. */
@Mixin(ItemStack.class)
abstract class AppleMigrationMixin {
    @Shadow @Final @Mutable private Holder<Item> item;
    @Shadow @Final @Mutable private PatchedDataComponentMap components;
    @Unique private boolean aste$migrating;

    @Inject(method = {"getItem", "typeHolder", "getComponents", "getComponentsPatch"}, at = @At("HEAD"))
    private void aste$migrate(CallbackInfoReturnable<?> callback) {
        if (aste$migrating || item == null || components == null || !ShatteredAppleItem.migrationEnabled) return;
        if (!ShatteredAppleItem.isLegacyCarrier(item.value())) return;
        aste$migrating = true;
        try {
            var replacement = ShatteredAppleItem.migrateStack((ItemStack)(Object)this, item.value());
            if (replacement != null) {
                item = replacement.typeHolder();
                components = PatchedDataComponentMap.fromPatch(item.value().components(), replacement.getComponentsPatch());
            }
        } finally { aste$migrating = false; }
    }
}
