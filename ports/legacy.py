"""Shared source/resource adapters for Minecraft 1.20.5–1.21.3."""
import re

def source(name,s,fmt):
    if fmt>=61:return s
    if name=='ShatteredAppleItem.java' and fmt>=57:
        s=s.replace('hasMainPack(context) ? ID : ResourceLocation.parse("minecraft:glistering_melon_slice")','hasMainPack(context) ? ResourceLocation.parse("aste:item/shattered_golden_apple") : ResourceLocation.parse("minecraft:item/glistering_melon_slice")')
    if fmt<48:s=s.replace('ResourceLocation.parse(', 'new ResourceLocation(').replace('net.minecraft.resources.new ResourceLocation(', 'new net.minecraft.resources.ResourceLocation(')
    if fmt>=57:return s
    s=s.replace('.id().location()', '.id()')
    s=s.replace('cooking.experience()', 'cooking.getExperience()')
    if name=='ShatteredAppleItem.java':
        s=s.replace('import xyz.nucleoid.packettweaker.PacketContext;','import net.minecraft.server.level.ServerPlayer;')
        s=s.replace('import net.minecraft.world.item.component.Consumable;','').replace('import net.minecraft.world.item.consume_effects.ApplyStatusEffectsConsumeEffect;','')
        s=s.replace('var consumable = old.get(DataComponents.CONSUMABLE);','var consumable = food;')
        a=s.index('            resistanceSequence=consumable.onConsumeEffects()');b=s.index('\n        }',a)
        s=s[:a]+'''            resistanceSequence=consumable.effects().stream().anyMatch(e -> e.probability()==1f &&
                e.effect().is(MobEffects.DAMAGE_RESISTANCE) && e.effect().getAmplifier()==amp && e.effect().getDuration()==(5-amp)*100);'''+s[b:]
        s=re.sub(r'^.*replacement.set\(DataComponents.ITEM_MODEL.*\n','',s,flags=re.M)
        s=s.replace('        var properties = new Item.Properties()', '''        var foodBuilder = new FoodProperties.Builder().nutrition(4).saturationModifier(1.2f).alwaysEdible();
        for (var effect : effects) foodBuilder.effect(effect, 1f);
        var properties = new Item.Properties()''')
        s=s.replace('            .setId(ResourceKey.create(Registries.ITEM, ID))\n','')
        a=s.index('            .food(new FoodProperties.Builder()');b=s.index('\n            .rarity(',a)
        s=s[:a]+'            .food(foodBuilder.build())'+s[b:]
        s=s.replace('PacketContext context','ServerPlayer player').replace('return Items.POISONOUS_POTATO;','return Items.GLISTERING_MELON_SLICE;')
        a=s.index('    @Override\n    public ResourceLocation getPolymerItemModel')
        s=s[:a]+'''    @Override
    public int getPolymerCustomModelData(ItemStack stack, ServerPlayer player) {
        return PolymerResourcePackUtils.hasMainPack(player) ? AppleResources.model : -1;
    }
}
'''
    if name=='AppleResources.java':
        s=s.replace('    private AppleResources() {}','    static int model;\n    private AppleResources() {}')
        s=s.replace('        PolymerResourcePackUtils.addModAssets("apple_enchant");','''        PolymerResourcePackUtils.addModAssets("apple_enchant");
        model=PolymerResourcePackUtils.requestModel(net.minecraft.world.item.Items.GLISTERING_MELON_SLICE,
            net.minecraft.resources.ResourceLocation.parse("aste:item/shattered_golden_apple")).value();''')
    if name=='AppleEnchant.java':
        s=s.replace('recipe.addProperty("ingredient","minecraft:enchanted_golden_apple");','var ingredient=new JsonObject();ingredient.addProperty("item","minecraft:enchanted_golden_apple");recipe.add("ingredient",ingredient);')
        if fmt<48:s=s.replace('data/aste/recipe','data/aste/recipes')
    if fmt<48:s=s.replace('ResourceLocation.parse(', 'new ResourceLocation(').replace('net.minecraft.resources.new ResourceLocation(', 'new net.minecraft.resources.ResourceLocation(')
    return s

def resources(res,fmt):
    if fmt<57:
        import json
        p=res/'shattered.json';data=json.loads(p.read_text());c=data['components'];c.pop('minecraft:item_model',None)
        consumable=c.pop('minecraft:consumable',None)
        if consumable:c['minecraft:food']['effects']=[{'effect':e,'probability':1.0} for e in consumable['on_consume_effects'][0]['effects']]
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    if fmt<48:
        for d in list((res/'data').glob('*/advancement')):d.rename(d.with_name('advancements'))
