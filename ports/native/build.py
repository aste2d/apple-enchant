"""Build native server-only Forge/NeoForge ports against installed official loaders."""
import json, os, re, shutil, subprocess, sys, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
LAB=Path(os.getenv('APPLE_TEST_CACHE',str(Path.home()/'Downloads/mooshroom-test')))
def build(game,loader):
    source=ROOT/'build/fabric'/game/'src/main'
    w=ROOT/'build/native'/loader/game;src=w/'src/uk/aste/apple';out=w/'classes'
    for d in (src,out):
        if d.exists():shutil.rmtree(d)
        d.mkdir(parents=True)
    shutil.copytree(source/'java/uk/aste/apple',src,dirs_exist_ok=True)
    for p in HERE.rglob('*.java'):
        dest=src/p.relative_to(HERE);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
    legacy=game.startswith('1.');ident='ResourceLocation' if game in ['1.20.5','1.20.6','1.21','1.21.1','1.21.2','1.21.3','1.21.4','1.21.5','1.21.6','1.21.7','1.21.8','1.21.9','1.21.10'] else 'Identifier'
    # Keep shared gameplay/menu code and replace loader wiring only.
    p=src/'AppleEnchant.java';s=p.read_text()
    s=re.sub(r'^import net.fabricmc.*;\n','',s,flags=re.M).replace(' implements ModInitializer','')
    start=s.index('    public void onInitialize(){');end=s.index('    static boolean enabled',start)
    init=s[start:end]
    commands=init[init.index('            var project='):init.rindex('        });')]
    commands=commands.replace('net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("kqc")','NativeEntry.isLoaded("kqc")')
    s=s[:start]+'    public static void initialize() {\n        try(var r=new InputStreamReader(Objects.requireNonNull(AppleEnchant.class.getResourceAsStream("/shattered.json")),java.nio.charset.StandardCharsets.UTF_8)) {\n            shattered=JsonParser.parseReader(r).getAsJsonObject();\n        } catch(IOException e){throw new UncheckedIOException(e);}\n        AppleResources.initialize();\n    }\n    public static void registerCommands(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d) {\n'+commands+'    }\n'+s[end:]
    s=s.replace('static void load(', 'public static void load(').replace('static void tick(', 'public static void tick(')
    s=s.replace('static void reload(', 'public static void reload(')
    s=s.replace('static boolean enabled(', 'public static boolean enabled(')
    s=s.replace('static final Map<UUID,Integer> progress','public static final Map<UUID,Integer> progress')
    p.write_text(s)
    p=src/'ShatteredAppleItem.java';s=p.read_text()
    s=re.sub(r'^import (eu.pb4|net.fabricmc|xyz.nucleoid).*;\n','',s,flags=re.M)
    s=s.replace(' implements PolymerItem','')
    s=s[:s.index('    @Override')]+ '}\n'
    s=s.replace('public static void register()', 'public static Item create()')
    s=s.replace('ITEM = Registry.register(BuiltInRegistries.ITEM, ID, new ShatteredAppleItem(properties));','return ITEM = new ShatteredAppleItem(properties);')
    p.write_text(s)
    p=src/'mixin/AppleMigrationMixin.java';s=p.read_text().replace('if (aste$migrating ||','if (uk.aste.apple.NativeItems.encoding() || uk.aste.apple.NativeItems.isWireStack((net.minecraft.world.item.ItemStack)(Object)this) || aste$migrating ||');p.write_text(s)
    libs=list((LAB/(loader+'-'+game)/'libraries').rglob('*.jar'))
    oldbus=not any('eventbus-7.' in p.name or 'eventbus-8.' in p.name for p in libs)
    forge=loader=='forge';ns='net.minecraftforge' if forge else 'net.neoforged.neoforge';fml='net.minecraftforge.fml' if forge else 'net.neoforged.fml'
    ctx=fml+'.javafmlmod.FMLJavaModLoadingContext context' if forge else 'net.neoforged.bus.api.IEventBus bus'
    bus=('context.getModEventBus().addListener(this::register);' if oldbus else 'RegisterEvent.getBus(context.getModBusGroup()).addListener(this::register);') if forge else 'bus.addListener(this::register);'
    modlist='isLoaded(id)' if forge and not legacy else 'get().isLoaded(id)'
    entry=f'package uk.aste.apple;\nimport {fml}.common.Mod;\nimport {ns}.registries.RegisterEvent;\nimport net.minecraft.core.registries.Registries;\n@Mod("apple_enchant")\npublic final class NativeEntry {{\n public NativeEntry({ctx}) {{ {bus} AppleEnchant.initialize(); }}\n public static boolean isLoaded(String id) {{ return {fml}.ModList.{modlist}; }}\n private void register(RegisterEvent event) {{event.register(Registries.ITEM, ShatteredAppleItem.ID, ShatteredAppleItem::create);}}\n}}\n'
    if forge and game in ['1.20.5','1.20.6','1.21']:
        entry=entry.replace('NativeEntry('+ctx+')','NativeEntry()').replace('context.getModEventBus()',fml+'.javafmlmod.FMLJavaModLoadingContext.get().getModEventBus()')
    (src/'NativeEntry.java').write_text(entry)
    vanilla=next((LAB/('quilt-'+game)/'versions'/game).glob('*.jar'))
    with zipfile.ZipFile(vanilla) as z:
        v=json.loads(z.read('version.json'));names=z.namelist()
    packv=v['pack_version'];fmt=packv.get('data_major',packv.get('data'));rformat=packv.get('resource_major',packv.get('resource'))
    for p in src.rglob('*.java'):
        s=p.read_text().replace('Identifier',ident).replace('@RESOURCE_FORMAT@',str(rformat))
        if legacy:
            s=s.replace('stack.typeHolder()', 'stack.getItem().builtInRegistryHolder()')
        if game in ['1.20.5','1.20.6','1.21','1.21.1','1.21.2','1.21.3','1.21.4','1.21.5']:s=s.replace('p.level()', 'p.serverLevel()')
        if p.name=='NativeStackCodecMixin.java' and game in ['1.20.5','1.20.6','1.21','1.21.1','1.21.2','1.21.3','1.21.4']:
            s=s.replace('import org.spongepowered.asm.mixin.Mixin;','import org.spongepowered.asm.mixin.*;\nimport org.spongepowered.asm.mixin.injection.callback.CallbackInfo;')
            s=s.replace('abstract class NativeStackCodecMixin {','abstract class NativeStackCodecMixin {\n @Shadow @Final @Mutable public static StreamCodec<RegistryFriendlyByteBuf,ItemStack> OPTIONAL_STREAM_CODEC;')
            a=s.index('    @Inject(');b=s.index('        cir.setReturnValue(',a)
            s=s[:a]+'''    @Inject(method="<clinit>",at=@At(value="FIELD",target="Lnet/minecraft/world/item/ItemStack;OPTIONAL_STREAM_CODEC:Lnet/minecraft/network/codec/StreamCodec;",opcode=179,shift=At.Shift.AFTER))
    private static void apple$codec(CallbackInfo ci) {
        var delegate=OPTIONAL_STREAM_CODEC;
'''+s[b:]
            s=s.replace('cir.setReturnValue(new StreamCodec<>() {','OPTIONAL_STREAM_CODEC=new StreamCodec<>() {').replace('        });','        };')
        if p.name=='NativeHoverMixin.java' and legacy:
            s=s.replace('ItemStackTemplate','ItemStack').replace('ItemStack.fromNonEmptyStack(NativeItems.wire(item.create()))','NativeItems.wire(item)')
            if game in ['1.20.5','1.20.6','1.21','1.21.1','1.21.2','1.21.3','1.21.4']:s=s.replace('HoverEvent.ShowItem.class','HoverEvent.ItemStackInfo.class').replace('method="<init>"','method="<init>(Lnet/minecraft/world/item/ItemStack;)V"')
        if p.name=='NativeTemplateMixin.java' and 'net/minecraft/world/item/ItemStackTemplate.class' not in names:p.unlink();continue
        if p.name=='NativeHashMixin.java' and 'net/minecraft/network/HashedStack.class' not in names:p.unlink();continue
        from legacy import native_source
        s=native_source(p.name,s,fmt)
        p.write_text(s)
    shutil.copytree(source/'resources',out,dirs_exist_ok=True)
    for p in [out/'fabric.mod.json',out/'aste.apple.mixins.json']:p.unlink(missing_ok=True)
    mixins=[p.stem for p in (src/'mixin').glob('*.java')]
    (out/'apple.native.mixins.json').write_text(json.dumps(dict(required=True,minVersion='0.8',package='uk.aste.apple.mixin',compatibilityLevel=('JAVA_17' if forge and game=='1.20.6' else 'JAVA_21'),mixins=sorted(mixins),injectors={'defaultRequire':1})))
    meta=out/'META-INF';meta.mkdir(exist_ok=True)
    (meta/'MANIFEST.MF').write_bytes(b'Manifest-Version: 1.0\r\nMixinConfigs: apple.native.mixins.json\r\n\r\n')
    toml=f'modLoader="javafml"\nloaderVersion="[1,)"\nlicense="All Rights Reserved"\n[[mods]]\nmodId="apple_enchant"\nversion="1.3.1+{game}"\ndisplayName="Apple Enchant"\nauthors="aste"\nlogoFile="apple-enchant.png"\n'
    toml+=('displayTest="IGNORE_SERVER_VERSION"\n' if forge else '[[mixins]]\nconfig="apple.native.mixins.json"\n')
    toml+=f'[[dependencies.apple_enchant]]\nmodId="minecraft"\n'+('mandatory=true\n' if forge else 'type="required"\n')+f'versionRange="[{game}]"\nordering="NONE"\nside="SERVER"\n'
    (meta/('mods.toml' if forge else 'neoforge.mods.toml')).write_text(toml)
    (out/'pack.mcmeta').write_text(json.dumps({'pack':{'description':'Apple Enchant','pack_format':fmt,**({'min_format':fmt,'max_format':[fmt,packv.get('data_minor',0)]} if fmt>=88 else {})}}))
    shutil.copyfile(ROOT/'LICENSE',out/'LICENSE')
    patched=[p for p in libs if p.name.endswith('-server.jar') and '/'+loader+'/' in str(p)]
    named=[p for p in libs if p.name.endswith(('-official.jar','-srg.jar'))]
    cp=list((LAB/('quilt-'+game)/'libraries/com/google/code/gson/gson').glob('*/*.jar'))+patched+named+([] if legacy else [vanilla])+libs+list((LAB/('quilt-'+game)/'libraries').rglob('*.jar'))
    javac=str(Path(os.getenv('APPLE_JAVA25_HOME','/Library/Java/JavaVirtualMachines/zulu-25.jdk/Contents/Home'))/'bin/javac')
    subprocess.run([javac,'-proc:none','--release','21' if legacy else '25','-cp',os.pathsep.join(map(str,cp)),'-d',str(out),*map(str,src.rglob('*.java'))],check=True)
    dest=ROOT/'build/releases'/f'apple-enchant-1.3.1+{game}-{loader}.jar'
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.rglob('*')):
            if p.is_file():z.write(p,p.relative_to(out))
    print(dest)
if __name__=='__main__':build(*sys.argv[1:])
