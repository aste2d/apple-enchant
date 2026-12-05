package uk.aste.apple;
import net.minecraft.world.item.*;
import net.minecraft.nbt.ListTag;
public final class NativeItems {
 private static final java.util.Map<ItemStack,Boolean> WIRES=java.util.Collections.synchronizedMap(new java.util.WeakHashMap<>());
 public static boolean isWireStack(ItemStack s){return WIRES.containsKey(s);}
 public static ItemStack wire(ItemStack s){
  if(s.isEmpty() || s.getItem()!=ShatteredAppleItem.ITEM)return s;
  var out=new ItemStack(Items.GLISTERING_MELON_SLICE,s.getCount());WIRES.put(out,true);
  if(s.hasTag())out.setTag(s.getTag().copy());
  var tag=out.getOrCreateTag();tag.putBoolean("aste_shattered_apple",true);tag.putInt("CustomModelData",145915);
  if(!s.hasCustomHoverName())out.setHoverName(s.getHoverName());
  if(!tag.contains("Enchantments") || tag.getList("Enchantments",10).isEmpty()) {
   var enchantments=new ListTag();var glint=new net.minecraft.nbt.CompoundTag();glint.putString("id","minecraft:unbreaking");glint.putShort("lvl",(short)1);enchantments.add(glint);tag.put("Enchantments",enchantments);tag.putInt("HideFlags",tag.getInt("HideFlags")|1);
  }
  WIRES.put(out,true);return out;
 }
 public static ItemStack server(ItemStack s){
  if(s.isEmpty() || s.getItem()!=Items.GLISTERING_MELON_SLICE || !s.hasTag() || !s.getTag().getBoolean("aste_shattered_apple"))return s;
  var out=new ItemStack(ShatteredAppleItem.ITEM,s.getCount());out.setTag(s.getTag().copy());out.removeTagKey("CustomModelData");return out;
 }
}
