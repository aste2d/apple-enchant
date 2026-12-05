package uk.aste.apple;

import net.minecraft.core.component.DataComponents;
import net.minecraft.resources.Identifier;
import net.minecraft.world.item.*;
import net.minecraft.world.item.component.CustomModelData;
import java.util.List;

/** Keep the registered server identity while sending an ordinary consumable to vanilla clients. */
public final class NativeItems {
    private static final java.util.Map<ItemStack,Boolean> WIRE_STACKS=java.util.Collections.synchronizedMap(new java.util.WeakHashMap<>());
    public static boolean isWireStack(ItemStack stack) { return WIRE_STACKS.containsKey(stack); }
    private static final ThreadLocal<Integer> ENCODING = ThreadLocal.withInitial(() -> 0);
    public static boolean encoding() { return ENCODING.get() != 0; }
    public static void begin() { ENCODING.set(ENCODING.get()+1); }
    public static void end() { int n=ENCODING.get()-1;if(n==0)ENCODING.remove();else ENCODING.set(n); }
    public static boolean nativeItem(ItemStack stack) {
        return ShatteredAppleItem.ITEM != null && !stack.isEmpty() && stack.getItem() == ShatteredAppleItem.ITEM;
    }
    public static ItemStack wire(ItemStack stack) {
        if (!nativeItem(stack)) return stack;
        var result = new ItemStack(Items.POISONOUS_POTATO, stack.getCount());
        // Include effective defaults, not only the custom item's component patch.
        result.applyComponents(stack.getComponents());
        result.set(DataComponents.ITEM_MODEL, Identifier.parse("minecraft:glistering_melon_slice"));
        result.set(DataComponents.CUSTOM_MODEL_DATA, new CustomModelData(List.of(),List.of(),List.of("aste:shattered_golden_apple"),List.of()));
        WIRE_STACKS.put(result,Boolean.TRUE);
        return result;
    }
    public static ItemStack server(ItemStack stack) {
        if (ShatteredAppleItem.ITEM == null || stack.isEmpty() || stack.getItem()!=Items.POISONOUS_POTATO || !ShatteredAppleItem.isSpecialApple(stack)) return stack;
        var result=new ItemStack(ShatteredAppleItem.ITEM,stack.getCount());
        result.applyComponents(stack.getComponentsPatch());
        result.remove(DataComponents.CUSTOM_MODEL_DATA);
        result.set(DataComponents.ITEM_MODEL,ShatteredAppleItem.ID);
        return result;
    }
}
