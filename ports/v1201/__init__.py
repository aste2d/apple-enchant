"""NBT-era adapters. Keep the shared menu and ritual; replace item/component APIs."""
from pathlib import Path
import shutil,json,re
HERE=Path(__file__).parent

def adapt(target):
    src=target/'src/main/java/uk/aste/apple'
    for p in (HERE/'java').rglob('*.java'):
        dst=target/'src/main/java'/p.relative_to(HERE/'java');dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst)
    p=src/'AppleEnchant.java';s=p.read_text().replace('.getAdvancements().get(','.getAdvancements().getAdvancement(')
    s=s.replace('recipe.add("result",result);','recipe.addProperty("result",item.equals("shattered")?"aste:shattered_golden_apple":result.get("id").getAsString());')
    p.write_text(s)
    p=src/'AppleMenu.java';s=p.read_text().replace('p.clientInformation().language()','AppleLanguage.get(p)').replace('.withColor(0x94c9ff)','.withStyle(style -> style.withColor(0x94c9ff))');p.write_text(s)
    p=src/'mixin/AppleBrewingMixin.java';s=p.read_text().replace('private void aste$', 'private static void aste$');p.write_text(s)
    resources=target/'src/main/resources'
    for p in (resources/'data').rglob('*.json'):
        obj=json.loads(p.read_text())
        if 'display' in obj:
            icon=obj['display']['icon'];icon['item']=icon.pop('id',icon.get('item'));icon.pop('components',None)
        p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    # Polymer 0.5's AutoHost defaults to localhost:25567. Serve its combined pack
    # on the actual game connection instead, as the newer ports do.
    native=HERE.parent/'native'
    host=(native/'AppleResources.java').read_text()
    host=host.replace('public final class AppleResources {','public final class AppleResources {\n    static int model;')
    host=host.replace('public static void initialize() {','''public static void initialize() {
        eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils.addModAssets("apple_enchant");
        model=eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils.requestModel(net.minecraft.world.item.Items.GLISTERING_MELON_SLICE,new net.minecraft.resources.ResourceLocation("aste:item/shattered_golden_apple")).value();
        net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents.SERVER_STARTED.register(server -> prepare());
    }
    private static void prepare() {''')
    a=host.index('            var bytes=new ByteArrayOutputStream();');b=host.index('hash=HexFormat',a)
    host=host[:a]+'''            if(!eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils.build())throw new IOException("Polymer resource pack build failed");
            pack=Files.readAllBytes(eu.pb4.polymer.resourcepack.api.PolymerResourcePackUtils.DEFAULT_PATH);'''+host[b:]
    host=host.replace('net.minecraft.network.protocol.common.ClientboundResourcePackPushPacket','net.minecraft.network.protocol.game.ClientboundResourcePackPacket').replace('new ClientboundResourcePackPushPacket(PACK_ID,url,hash,false,Optional.empty())','new ClientboundResourcePackPacket(url,hash,false,null)')
    (src/'AppleResources.java').write_text(host)
    hosting=['NativeHttpMixin','NativeHandshakeMixin','NativeJoinMixin']
    for name in hosting:
        text=(native/'mixin'/f'{name}.java').read_text().replace('import net.minecraft.server.network.CommonListenerCookie;','').replace(',CommonListenerCookie cookie','').replace('packet.hostName()','packet.getHostName()').replace('packet.port()','packet.getPort()')
        (src/'mixin'/f'{name}.java').write_text(text)
    p=resources/'aste.apple.mixins.json';obj=json.loads(p.read_text());obj['compatibilityLevel']='JAVA_17';obj['mixins']+=['AppleLanguageMixin']+hosting;p.write_text(json.dumps(obj,indent=2))
    p=resources/'fabric.mod.json';obj=json.loads(p.read_text());obj['depends']['java']='>=17';obj['depends'].pop('polymer-autohost',None);p.write_text(json.dumps(obj,indent=2))
    p=target/'build.gradle';s=p.read_text();s=re.sub(r'^.*include modImplementation.*polymer-autohost.*\n','',s,flags=re.M);s+='\ntasks.withType(JavaCompile).configureEach { options.release = 17 }\n';p.write_text(s)
