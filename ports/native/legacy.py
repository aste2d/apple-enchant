"""Native-loader adapters for pre-1.21.4 item models and components."""
import json,re

def native_source(name,s,fmt):
    if fmt<48:s=s.replace('ResourceLocation.parse(', 'new ResourceLocation(').replace('net.minecraft.resources.new ResourceLocation(', 'new net.minecraft.resources.ResourceLocation(')
    if fmt>=61:return s
    if name=='NativeItems.java':
        s=s.replace('new CustomModelData(List.of(),List.of(),List.of("aste:shattered_golden_apple"),List.of())','new CustomModelData(145915)')
        s=s.replace('"minecraft:glistering_melon_slice"','"minecraft:item/glistering_melon_slice"')
    if name=='AppleResources.java':
        model={'parent':'minecraft:item/generated','textures':{'layer0':'minecraft:item/glistering_melon_slice'},'overrides':[{'predicate':{'custom_model_data':145915},'model':'aste:item/shattered_golden_apple'}]}
        line='                String model='+json.dumps(json.dumps(model,separators=(',',':')))+';'
        s=re.sub(r'                String model=.*;',lambda _:line,s)
        s=s.replace('assets/minecraft/items/glistering_melon_slice.json','assets/minecraft/models/item/glistering_melon_slice.json')
    if fmt<57 and name=='NativeItems.java':
        s=s.replace('Items.POISONOUS_POTATO','Items.GLISTERING_MELON_SLICE')
        s=re.sub(r'^.*\.set\(DataComponents.ITEM_MODEL.*\n','',s,flags=re.M)
    return s
