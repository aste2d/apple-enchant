"""Build the complete NBT-era Forge port with official mappings and SRG reobfuscation."""
from pathlib import Path
import json,re,shutil,subprocess,os,sys
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).parent

def prepare():
 w=ROOT/'build/forge1201';src=w/'src/main/java/uk/aste/apple';res=w/'src/main/resources'
 if (w/'src').exists():shutil.rmtree(w/'src')
 shutil.copytree(ROOT/'build/fabric/1.20.1/src/main/java/uk/aste/apple',src)
 shutil.copytree(ROOT/'build/fabric/1.20.1/src/main/resources',res)
 for p in (ROOT/'ports/native').rglob('*.java'):
  if p.stem in ['NativeHashMixin','NativeTemplateMixin','NativeStackCodecMixin','NativeItems']:continue
  d=src/p.relative_to(ROOT/'ports/native');d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)
 p=src/'AppleEnchant.java';s=p.read_text();s=re.sub(r'^import net.fabricmc.*;\n','',s,flags=re.M).replace(' implements ModInitializer','')
 start=s.index('    public void onInitialize(){');end=s.index('    static boolean enabled',start);init=s[start:end]
 commands=init[init.index('            var project='):init.rindex('        });')].replace('net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("kqc")','net.minecraftforge.fml.ModList.get().isLoaded("kqc")')
 s=s[:start]+'''    public static void initialize() {
        try(var r=new InputStreamReader(java.util.Objects.requireNonNull(AppleEnchant.class.getResourceAsStream("/shattered.json")),java.nio.charset.StandardCharsets.UTF_8)) { shattered=JsonParser.parseReader(r).getAsJsonObject(); } catch(IOException e){throw new UncheckedIOException(e);}
        AppleResources.initialize();
    }
    public static void registerCommands(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d) {
'''+commands+'    }\n'+s[end:]
 for a in ['load','tick','reload']:s=s.replace('static void '+a+'(','public static void '+a+'(')
 s=s.replace('static boolean enabled(','public static boolean enabled(').replace('static final Map<UUID,Integer> progress','public static final Map<UUID,Integer> progress');p.write_text(s)
 p=src/'ShatteredAppleItem.java';s=p.read_text();s=re.sub(r'^import eu.pb4.*;\n','',s,flags=re.M).replace(' implements PolymerItem','')
 s=re.sub(r'    @Override public (Item getPolymerItem|int getPolymerCustomModelData).*\n','',s)
 s=s.replace('public static void register()','public static Item create()').replace('ITEM = Registry.register(BuiltInRegistries.ITEM, ID, new ShatteredAppleItem(properties));','return ITEM = new ShatteredAppleItem(properties);');p.write_text(s)
 p=src/'NativeEntry.java';p.write_text('''package uk.aste.apple;
@net.minecraftforge.fml.common.Mod("apple_enchant")
public final class NativeEntry {
 public NativeEntry(){net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext.get().getModEventBus().addListener(this::register);AppleEnchant.initialize();}
 private void register(net.minecraftforge.registries.RegisterEvent event){event.register(net.minecraft.core.registries.Registries.ITEM,ShatteredAppleItem.ID,ShatteredAppleItem::create);}
}
''')
 p=src/'mixin/AppleMigrationMixin.java';s=p.read_text().replace(' @Shadow private CompoundTag tag;', ' @Shadow private CompoundTag tag;\n @Shadow(remap=false) @Final @Mutable private net.minecraft.core.Holder.Reference<Item> delegate;').replace('item=next.getItem();tag=next.getTag();', 'item=next.getItem();delegate=net.minecraftforge.registries.ForgeRegistries.ITEMS.getDelegateOrThrow(item);tag=next.getTag();').replace('if(aste$migrating ||','if(uk.aste.apple.NativeItems.isWireStack((ItemStack)(Object)this) || aste$migrating ||');p.write_text(s)
 for p in src.rglob('*.java'):
  s=p.read_text().replace('Identifier','ResourceLocation').replace('ResourceLocation.parse(','new ResourceLocation(').replace('p.level()','p.serverLevel()')
  if p.name=='NativeJoinMixin.java':s=s.replace('import net.minecraft.server.network.CommonListenerCookie;','').replace(',CommonListenerCookie cookie','')
  if p.name=='NativeHandshakeMixin.java':s=s.replace('packet.hostName()','packet.getHostName()').replace('packet.port()','packet.getPort()')
  if p.name=='NativeHoverMixin.java':s=s.replace('NativeItems.begin();try{return NativeItems.wire(item);}finally{NativeItems.end();}','return NativeItems.wire(item);').replace('NativeItems.begin();try{','').replace('}finally{NativeItems.end();}','').replace('ItemStackTemplate','ItemStack').replace('ItemStack.fromNonEmptyStack(NativeItems.wire(item.create()))','NativeItems.wire(item)').replace('HoverEvent.ShowItem.class','HoverEvent.ItemStackInfo.class').replace('method="<init>"','method="<init>(Lnet/minecraft/world/item/ItemStack;)V"')
  if p.name=='AppleResources.java':
   s=s.replace('@RESOURCE_FORMAT@','15').replace('net.minecraft.network.protocol.common.ClientboundResourcePackPushPacket','net.minecraft.network.protocol.game.ClientboundResourcePackPacket').replace('new ClientboundResourcePackPushPacket(PACK_ID,url,hash,false,Optional.empty())','new ClientboundResourcePackPacket(url,hash,false,null)')
   model={'parent':'minecraft:item/generated','textures':{'layer0':'minecraft:item/glistering_melon_slice'},'overrides':[{'predicate':{'custom_model_data':145915},'model':'aste:item/shattered_golden_apple'}]}
   s=re.sub(r'                String model=.*;',lambda _:'                String model='+json.dumps(json.dumps(model,separators=(',',':')))+';',s).replace('assets/minecraft/items/glistering_melon_slice.json','assets/minecraft/models/item/glistering_melon_slice.json')
  p.write_text(s)
 for p in (HERE/'forge').rglob('*.java'):
  d=src/p.relative_to(HERE/'forge');d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)
 for n in ['fabric.mod.json','aste.apple.mixins.json']:(res/n).unlink(missing_ok=True)
 (res/'apple.native.mixins.json').write_text(json.dumps(dict(required=True,minVersion='0.8',package='uk.aste.apple.mixin',compatibilityLevel='JAVA_17',refmap='apple.refmap.json',mixins=sorted(p.stem for p in (src/'mixin').glob('*.java')),injectors={'defaultRequire':1})))
 (res/'META-INF').mkdir(exist_ok=True)
 (res/'META-INF/mods.toml').write_text('''modLoader="javafml"
loaderVersion="[47,)"
license="All Rights Reserved"
[[mods]]
modId="apple_enchant"
version="1.3.3+1.20.1"
displayName="Apple Enchant"
authors="aste"
logoFile="apple-enchant.png"
displayTest="IGNORE_SERVER_VERSION"
[[dependencies.apple_enchant]]
modId="minecraft"
mandatory=true
versionRange="[1.20.1]"
ordering="NONE"
side="SERVER"
''')
 (res/'pack.mcmeta').write_text(json.dumps({'pack':{'description':'Apple Enchant','pack_format':15}}));shutil.copy2(ROOT/'LICENSE',res/'LICENSE')
 (w/'settings.gradle').write_text("pluginManagement { repositories { gradlePluginPortal(); maven { url = 'https://maven.minecraftforge.net/' }; maven { url = 'https://repo.spongepowered.org/repository/maven-public/' } } }\nrootProject.name='apple-enchant'\n")
 (w/'build.gradle').write_text('''plugins {
 id 'java'
 id 'net.minecraftforge.gradle' version '6.0.54'
 id 'org.spongepowered.mixin' version '0.7-SNAPSHOT'
}
group='uk.aste'
version='1.3.3+1.20.1-forge'
java { toolchain.languageVersion = JavaLanguageVersion.of(17) }
tasks.withType(JavaCompile).configureEach { options.release=17 }
minecraft { mappings channel: 'official', version: '1.20.1' }
repositories { mavenCentral(); maven { url = 'https://repo.spongepowered.org/repository/maven-public/' } }
dependencies {
 minecraft 'net.minecraftforge:forge:1.20.1-47.4.29'
 annotationProcessor 'org.spongepowered:mixin:0.8.5:processor'
}
mixin { add sourceSets.main, 'apple.refmap.json'; config 'apple.native.mixins.json' }
jar { manifest { attributes 'MixinConfigs':'apple.native.mixins.json' }; finalizedBy 'reobfJar' }
''')
 java17=os.environ.get('APPLE_JAVA17_HOME') or str(next((Path.home()/'Downloads/mooshroom-test/tools/java17').glob('*/Contents/Home')))
 java21=os.environ.get('APPLE_JAVA21_HOME','/private/tmp/kqc-tools/zulu21.40.17-ca-jdk21.0.6-macosx_aarch64/zulu-21.jdk/Contents/Home')
 (w/'gradle.properties').write_text('org.gradle.jvmargs=-Xmx2G\norg.gradle.java.installations.paths='+java17+','+java21+'\n')
 return w
if __name__=='__main__':
 w=prepare()
 gradle=next((Path.home()/'.gradle/wrapper/dists/gradle-8.14.3-bin').glob('*/gradle-8.14.3/bin/gradle'))
 subprocess.run([str(gradle),'build','--no-daemon','--max-workers=2','--console=plain'],cwd=w,check=True)
 shutil.copy2(w/'build/libs/apple-enchant-1.3.3+1.20.1-forge.jar',ROOT/'build/releases/apple-enchant-1.3.3+1.20.1-forge.jar')
