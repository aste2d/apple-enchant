package uk.aste.apple;

import eu.pb4.polymer.core.api.item.PolymerItem;
import eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils;
import java.util.ArrayList;
import net.fabricmc.fabric.api.networking.v1.context.PacketContext;
import net.minecraft.core.HolderLookup;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.*;
import net.minecraft.world.item.component.Consumable;
import net.minecraft.world.item.component.CustomData;
import net.minecraft.world.item.consume_effects.ApplyStatusEffectsConsumeEffect;

/** A real server item: vanilla melon brewing recipes cannot match it. */
public final class ShatteredAppleItem extends Item implements PolymerItem {
    public static final Identifier ID = Identifier.parse("aste:shattered_golden_apple");
    public static Item ITEM;

    public static boolean isSpecialApple(ItemStack stack) {
        var data = stack.get(DataComponents.CUSTOM_DATA);
        var flag = new CompoundTag();
        flag.putBoolean("aste_shattered_apple", true);
        return data != null && data.matchedBy(flag);
    }

    public static volatile boolean migrationEnabled;

    public static boolean isLegacyCarrier(Item item) {
        return item == Items.GLISTERING_MELON_SLICE || item == Items.POISONOUS_POTATO;
    }

    public static ItemStack migrateStack(ItemStack old, Item carrier) {
        if (ITEM == null || !isLegacyCarrier(carrier)) return null;
        var food = old.get(DataComponents.FOOD);
        var name = old.get(DataComponents.CUSTOM_NAME);
        var consumable = old.get(DataComponents.CONSUMABLE);
        // Historical datapacks lacked a custom_data marker. Their distinctive
        // five-step resistance sequence also identifies player-renamed apples.
        boolean resistanceSequence = consumable != null;
        for (int amplifier=0; amplifier<=4 && resistanceSequence; amplifier++) {
            final int amp=amplifier;
            resistanceSequence=consumable.onConsumeEffects().stream()
                .filter(e -> e instanceof ApplyStatusEffectsConsumeEffect)
                .map(e -> (ApplyStatusEffectsConsumeEffect)e)
                .anyMatch(e -> e.probability()==1f && e.effects().stream().anyMatch(effect ->
                    effect.is(MobEffects.RESISTANCE) && effect.getAmplifier()==amp && effect.getDuration()==(5-amp)*100));
        }
        boolean legacy = carrier == Items.GLISTERING_MELON_SLICE
            && food != null && food.nutrition() == 4 && Math.abs(food.saturation() - 9.6f) < .01f
            && Boolean.TRUE.equals(old.get(DataComponents.ENCHANTMENT_GLINT_OVERRIDE))
            && resistanceSequence;
        if (!isSpecialApple(old) && !legacy) return null;
        var replacement = new ItemStack(ITEM, old.getCount());
        replacement.applyComponents(old.getComponentsPatch());
        replacement.remove(DataComponents.PROFILE);
        replacement.remove(DataComponents.CUSTOM_MODEL_DATA);
        replacement.set(DataComponents.ITEM_MODEL, ID);
        var identity = replacement.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY).copyTag();
        identity.putBoolean("aste_shattered_apple", true);
        replacement.set(DataComponents.CUSTOM_DATA, CustomData.of(identity));
        if (name != null) replacement.set(DataComponents.CUSTOM_NAME,
            name.copy().withStyle(style -> style.withItalic(true)));
        return replacement;
    }

    static void migrateInventory(net.minecraft.server.level.ServerPlayer player) {
        var inventory = player.getInventory();
        for (int slot = 0; slot < inventory.getContainerSize(); slot++) {
            var old = inventory.getItem(slot);
            var replacement = migrateStack(old, old.getItem());
            if (replacement != null) inventory.setItem(slot, replacement);
        }
        inventory.setChanged();
        player.containerMenu.broadcastChanges();
    }

    private ShatteredAppleItem(Properties properties) { super(properties); }

    public static void register() {
        var effects = new ArrayList<MobEffectInstance>();
        effects.add(new MobEffectInstance(MobEffects.GLOWING, 100, 0, true, true));
        effects.add(new MobEffectInstance(MobEffects.INVISIBILITY, 100, 0, true, true));
        for (int amplifier = 4; amplifier >= 0; amplifier--)
            effects.add(new MobEffectInstance(MobEffects.RESISTANCE, (5 - amplifier) * 100, amplifier));
        var identity = new CompoundTag();
        identity.putBoolean("aste_shattered_apple", true);
        var properties = new Item.Properties()
            .setId(ResourceKey.create(Registries.ITEM, ID))
            .food(new FoodProperties.Builder().nutrition(4).saturationModifier(1.2f).alwaysEdible().build(),
                Consumable.builder().onConsume(new ApplyStatusEffectsConsumeEffect(effects)).build())
            .rarity(Rarity.RARE)
            .component(DataComponents.ENCHANTMENT_GLINT_OVERRIDE, true)
            .component(DataComponents.CUSTOM_DATA, CustomData.of(identity))
            .component(DataComponents.CUSTOM_NAME, Component.translatableWithFallback(
                "item.aste.shattered_golden_apple", "Shattered Golden Apple")
                .withStyle(style -> style.withColor(0xff55ff).withItalic(true)));
        ITEM = Registry.register(BuiltInRegistries.ITEM, ID, new ShatteredAppleItem(properties));
    }

    @Override
    public Item getPolymerItem(ItemStack stack, PacketContext context) {
        // A consumable carrier with no ordinary brewing or crafting recipe.
        return Items.POISONOUS_POTATO;
    }

    @Override
    public Identifier getPolymerItemModel(ItemStack stack, PacketContext context, HolderLookup.Provider registries) {
        return PolymerResourcePackUtils.hasMainPack(context) ? ID : Identifier.parse("minecraft:glistering_melon_slice");
    }
}
