"""Build isolated Fabric source ports. Compile success is not acceptance."""
import json
import os
import legacy
from pathlib import Path
import shutil
import subprocess
import sys
from datapack import ROOT, TARGETS, transform

DEPS={
 '1.20.1':('0.92.13+1.20.1','0.5.19+1.20.1'),
 '1.20.5':('0.97.8+1.20.5','0.8.0-beta.7+1.20.5'),
 '1.20.6':('0.100.8+1.20.6','0.8.5+1.20.6'),
 '1.21':('0.102.0+1.21','0.9.9+1.21'),
 '1.21.1':('0.116.19+1.21.1','0.9.19+1.21.1'),
 '1.21.2':('0.106.1+1.21.2','0.10.0+1.21.2'),
 '1.21.3':('0.114.1+1.21.3','0.10.2+1.21.3'),
 '1.21.4':('0.119.4+1.21.4','0.11.8+1.21.4'),
 '1.21.5':('0.128.2+1.21.5','0.12.6+1.21.5'),
 '1.21.6':('0.128.2+1.21.6','0.13.3+1.21.6'),
 '1.21.7':('0.129.0+1.21.7','0.13.7+1.21.8'),
 '1.21.8':('0.136.1+1.21.8','0.13.13+1.21.8'),
 '1.21.9':('0.134.1+1.21.9','0.14.2+1.21.9'),
 '1.21.10':('0.138.4+1.21.10','0.14.4+1.21.10'),
 '1.21.11':('0.141.6+1.21.11','0.15.2+1.21.11'),
 '26.1':('0.155.3+26.1.2','0.16.5+26.1.2'),
 '26.1.1':('0.155.3+26.1.2','0.16.5+26.1.2'),
 '26.1.2':('0.155.3+26.1.2','0.16.5+26.1.2'),
 '26.2':('0.161.0+26.2','0.17.5+26.2'),
 '26.3':('0.166.2+26.3','0.18.7+26.3')}

def build(game):
    if game == '26.4':
        target = ROOT/'build/fabric'/game
        shutil.copytree(ROOT/'fabric',target,ignore=shutil.ignore_patterns('build','.gradle'),dirs_exist_ok=True)
        subprocess.run(['patch','-p1','-i',str(ROOT/'ports/fabric-26.4.patch')],cwd=target,check=True)
        if os.getenv('APPLE_GENERATE_ONLY') != '1':
            subprocess.run(['./gradlew','build','--console=plain'],cwd=target,check=True)
        return
    api,poly=DEPS[game]; old=game.startswith('1.'); fmt=15 if game=='1.20.1' else TARGETS[game]
    target=ROOT/'build/fabric'/game;target.mkdir(parents=True,exist_ok=True)
    if (target/'src').exists():shutil.rmtree(target/'src')
    shutil.copytree(ROOT/'fabric/src',target/'src')
    shutil.copytree(ROOT/'fabric/gradle',target/'gradle',dirs_exist_ok=True)
    for name in ('gradlew','settings.gradle'):shutil.copy2(ROOT/'fabric'/name,target/name)
    gradle=(ROOT/'fabric/build.gradle').read_text().replace('0.166.2+26.3',api).replace('0.18.7+26.3',poly).replace('26.3',game)
    if old:
        gradle=gradle.replace("id 'net.fabricmc.fabric-loom'", "id 'net.fabricmc.fabric-loom-remap'")
        gradle=gradle.replace("    minecraft",'    mappings loom.officialMojangMappings()\n    minecraft',1)
        gradle=gradle.replace("    implementation 'net.fabricmc", "    modImplementation 'net.fabricmc")
        gradle=gradle.replace('include implementation(', 'include modImplementation(')
        gradle=gradle.replace('JavaLanguageVersion.of(25)','JavaLanguageVersion.of(21)')
    (target/'build.gradle').write_text(gradle)
    (target/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx2G\norg.gradle.java.installations.paths=/private/tmp/kqc-tools/zulu21.40.17-ca-jdk21.0.6-macosx_aarch64/zulu-21.jdk/Contents/Home,/Library/Java/JavaVirtualMachines/zulu-25.jdk/Contents/Home\n')
    for p in (target/'src/main/java').rglob('*.java'):
        s=p.read_text()
        if old:
            s=s.replace('net.fabricmc.fabric.api.networking.v1.context.PacketContext','xyz.nucleoid.packettweaker.PacketContext')
            s=s.replace(', HolderLookup.Provider registries','')
        if game!='26.3':s=s.replace(',net.minecraft.util.Prediction.SERVER_ONLY','')
        if old:
            if fmt<94:s=s.replace('Identifier','ResourceLocation')
            if fmt<88:s=s.replace('player.nameAndId()','player.getGameProfile()').replace('p.nameAndId()','p.getGameProfile()')
            if fmt<94:s=s.replace('Commands.hasPermission(Commands.LEVEL_GAMEMASTERS).test(source)','source.hasPermission(2)')
            if fmt<80:s=s.replace('p.level()', 'p.serverLevel()').replace('player.level()', 'player.serverLevel()')
            s=s.replace(',net.minecraft.util.Prediction.SERVER_ONLY','')
            if fmt<94:s=s.replace('.id().identifier()', '.id().location()')
        if fmt<71:
            s=s.replace('MobEffects.RESISTANCE','MobEffects.DAMAGE_RESISTANCE')
            s=s.replace('new ClickEvent.RunCommand(', 'new ClickEvent(ClickEvent.Action.RUN_COMMAND, ')
            s=s.replace('new ClickEvent.SuggestCommand(', 'new ClickEvent(ClickEvent.Action.SUGGEST_COMMAND, ')
            s=s.replace('new HoverEvent.ShowText(', 'new HoverEvent(HoverEvent.Action.SHOW_TEXT, ')
        if p.name=='AppleEnchant.java':
            pack_fields=(f'\\"min_format\\":{fmt},\\"max_format\\":[{fmt},1]' if fmt>=88 else f'\\"pack_format\\":{fmt}')
            s=s.replace('\\"min_format\\":121,\\"max_format\\":121',pack_fields)
            if fmt<121:s=s.replace(' * (k.equals("furnace") ? 1 : 2)','')
        if p.name=='AppleMigrationMixin.java' and old:
            s=s.replace('Holder<Item> item','Item item').replace('item.value()', 'item')
            s=s.replace('replacement.typeHolder()', 'replacement.getItem()').replace('"typeHolder", ', '')
        if p.name=='AppleBrewingMixin.java' and game!='26.3':
            s='''package uk.aste.apple.mixin;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.alchemy.PotionBrewing;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import uk.aste.apple.ShatteredAppleItem;
@Mixin(PotionBrewing.class)
abstract class AppleBrewingMixin {
 @Inject(method="isIngredient", at=@At("HEAD"), cancellable=true)
 private void aste$ingredient(ItemStack stack,CallbackInfoReturnable<Boolean> cir) {
  if(ShatteredAppleItem.isSpecialApple(stack))cir.setReturnValue(false);
 }
 @Inject(method="hasMix", at=@At("HEAD"), cancellable=true)
 private void aste$mix(ItemStack input,ItemStack reagent,CallbackInfoReturnable<Boolean> cir) {
  if(ShatteredAppleItem.isSpecialApple(reagent))cir.setReturnValue(false);
 }
}
'''
        s=legacy.source(p.name,s,fmt)
        if game=='1.21.2':s=s.replace('hasMainPack(context)', 'hasMainPack(context.getPlayer())')
        p.write_text(s)
    res=target/'src/main/resources'
    for p in res.rglob('*.json'):
        data=transform(json.loads(p.read_text()),fmt)
        if old and 'compatibilityLevel' in data:data['compatibilityLevel']='JAVA_21'
        if p.name=='fabric.mod.json':
            data['version']='1.3.0+'+game
            data['depends'].update(minecraft=game,java='>=21' if old else '>=25',fabricloader='>=0.19.5')
            for key in ['polymer-core','polymer-resource-pack','polymer-autohost']:data['depends'][key]='>='+poly
        if p.name=='root.json' and fmt<71 and 'display' in data:
            data['display']['background']='minecraft:textures/block/moss_block.png'
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    legacy.resources(res,fmt)
    if game=='1.20.1':
        from v1201 import adapt
        adapt(target)
    patches=ROOT/'ports/patches'/game
    if patches.exists():
        for patch in sorted(patches.glob('*.patch')):subprocess.run(['git','apply','--no-index',str(patch)],cwd=target,check=True)
    if os.getenv('APPLE_GENERATE_ONLY')=='1':return
    subprocess.run(['./gradlew','build','--console=plain','--no-daemon','--max-workers=2'],cwd=target,check=True)

if __name__=='__main__':build(sys.argv[1])
