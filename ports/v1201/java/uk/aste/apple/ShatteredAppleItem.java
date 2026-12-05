package uk.aste.apple;
import eu.pb4.polymer.core.api.item.PolymerItem;
import eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.effect.*;
import net.minecraft.world.item.*;

public final class ShatteredAppleItem extends Item implements PolymerItem {
    public static final ResourceLocation ID=new ResourceLocation("aste:shattered_golden_apple");
    public static Item ITEM;
    public static volatile boolean migrationEnabled;
    public static boolean isSpecialApple(ItemStack s) { return s.getItem()==ITEM || s.hasTag() && s.getTag().getBoolean("aste_shattered_apple"); }
    public static boolean isLegacyCarrier(Item i){return i==Items.GLISTERING_MELON_SLICE || i==Items.POISONOUS_POTATO;}
    public static ItemStack migrateStack(ItemStack old,Item carrier){
        if(ITEM==null || !isLegacyCarrier(carrier) || !old.hasTag() || !old.getTag().getBoolean("aste_shattered_apple"))return null;
        var out=new ItemStack(ITEM,old.getCount());out.setTag(old.getTag().copy());out.removeTagKey("CustomModelData");out.removeTagKey("SkullOwner");
        if(old.hasCustomHoverName())out.setHoverName(old.getHoverName().copy().withStyle(s->s.withItalic(true)));
        return out;
    }
    static void migrateInventory(ServerPlayer p){
        var inv=p.getInventory();for(int i=0;i<inv.getContainerSize();i++){var old=inv.getItem(i);var n=migrateStack(old,old.getItem());if(n!=null)inv.setItem(i,n);}inv.setChanged();p.containerMenu.broadcastChanges();
    }
    private ShatteredAppleItem(Properties p){super(p);}
    public static void register(){
        var food=new FoodProperties.Builder().nutrition(4).saturationMod(1.2f).alwaysEat();
        food.effect(new MobEffectInstance(MobEffects.GLOWING,100,0,true,true),1f).effect(new MobEffectInstance(MobEffects.INVISIBILITY,100,0,true,true),1f);
        for(int a=4;a>=0;a--)food.effect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE,(5-a)*100,a),1f);
        var properties=new Item.Properties().food(food.build()).rarity(Rarity.RARE);
        ITEM = Registry.register(BuiltInRegistries.ITEM, ID, new ShatteredAppleItem(properties));
    }
    @Override public Component getName(ItemStack stack){return Component.translatableWithFallback("item.aste.shattered_golden_apple","Shattered Golden Apple").withStyle(s->s.withColor(0xff55ff).withItalic(true));}
    @Override public boolean isFoil(ItemStack s){return true;}
    @Override public Item getPolymerItem(ItemStack s,ServerPlayer p){return Items.GLISTERING_MELON_SLICE;}
    @Override public int getPolymerCustomModelData(ItemStack s,ServerPlayer p){return PolymerResourcePackUtils.hasPack(p)?AppleResources.model:-1;}
}
