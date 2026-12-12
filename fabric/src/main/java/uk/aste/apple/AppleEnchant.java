package uk.aste.apple;

import com.google.gson.*;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import java.nio.file.*;
import java.io.*;
import java.util.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.event.lifecycle.v1.*;
import net.minecraft.commands.*;
import net.minecraft.network.chat.*;
import net.minecraft.ChatFormatting;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.storage.LevelResource;
import static net.minecraft.commands.Commands.*;

public final class AppleEnchant implements ModInitializer {
    static final String MENU="/aste settings project aste:loaded/apple_enchant ";
    static final String EDIT="/aste apple_set ";
    static final List<String> STATIONS=List.of("furnace","smoker","blast_furnace");
    static final List<String> OUTPUTS=List.of("shattered","golden_apple","gold_nugget","apple");
    static final List<String> SPEEDS=List.of("fast","normal","slow");
    static final Properties config=new Properties();
    static final Map<UUID,Integer> progress=new HashMap<>();
    static boolean reloading, recipesChanged;
    static Path configFile, pack;
    static JsonObject shattered;
    public void onInitialize(){
        ShatteredAppleItem.register();
        AppleResources.initialize();
        try(var r=new InputStreamReader(Objects.requireNonNull(getClass().getResourceAsStream("/shattered.json")),java.nio.charset.StandardCharsets.UTF_8)){
            shattered=JsonParser.parseReader(r).getAsJsonObject();
        }catch(IOException e){throw new UncheckedIOException(e);}
        ServerLifecycleEvents.SERVER_STARTING.register(AppleEnchant::load);
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> ShatteredAppleItem.migrationEnabled = false);
        ServerLifecycleEvents.SERVER_STARTED.register(s->{if(recipesChanged || !s.getPackRepository().getSelectedIds().contains("file/aste-apple-recipes"))reload(s,null,null);});
        ServerTickEvents.END_SERVER_TICK.register(s->{

            if(!enabled("ritual")){progress.clear();return;}
            for(var p:s.getPlayerList().getPlayers()) tick(p);
        });
        net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents.DISCONNECT.register((h,s)->progress.remove(h.getPlayer().getUUID()));
        CommandRegistrationCallback.EVENT.register((d,r,e)->{
            var project=literal("aste:loaded/apple_enchant").executes(c->menu(c.getSource(),1));
            for(int i=1;i<=2;i++){final int n=i; project.then(literal(""+n).executes(c->menu(c.getSource(),n)));}
            var shared=literal("aste:apple_enchant").requires(source -> source.getEntity() instanceof ServerPlayer player ? source.getServer().getPlayerList().isOp(player.nameAndId()) : Commands.hasPermission(Commands.LEVEL_GAMEMASTERS).test(source))
                .then(literal("enable").executes(c->edit(c.getSource(),"ritual","true")))
                .then(literal("disable").executes(c->edit(c.getSource(),"ritual","false")));
            var settings = literal("settings").then(literal("entry").then(shared)).then(literal("project").then(project));
            if (!net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("kqc")) {
                settings.executes(c -> menu(c.getSource(), 1));
            }
            d.register(literal("aste").then(literal("apple_migrate")
                .requires(source -> source.getEntity() instanceof ServerPlayer player ? source.getServer().getPlayerList().isOp(player.nameAndId()) : Commands.hasPermission(Commands.LEVEL_GAMEMASTERS).test(source))
                .executes(c -> migrate(c.getSource()))));
            d.register(literal("aste").then(settings)
                .then(literal("apple_set").requires(source -> source.getEntity() instanceof ServerPlayer player ? source.getServer().getPlayerList().isOp(player.nameAndId()) : Commands.hasPermission(Commands.LEVEL_GAMEMASTERS).test(source))
                .then(argument("setting",StringArgumentType.word()).then(argument("value",StringArgumentType.greedyString())
                    .executes(c->edit(c.getSource(),StringArgumentType.getString(c,"setting"),StringArgumentType.getString(c,"value")))))));
        });
    }
    static boolean enabled(String k){return Boolean.parseBoolean(config.getProperty(k));}
    static int number(String k){return Integer.parseInt(config.getProperty(k));}
    static void load(MinecraftServer s){
        progress.clear(); reloading=false;recipesChanged=false;config.clear();
        config.setProperty("migration","false");ShatteredAppleItem.migrationEnabled=false;
        config.setProperty("ritual","true");config.setProperty("xp","1395");config.setProperty("levels","0");config.setProperty("speed","normal");
        for(int i=0;i<3;i++){
            String k=STATIONS.get(i);config.setProperty(k,"true");
            config.setProperty(k+"_output",List.of("gold_nugget","apple","shattered").get(i));config.setProperty(k+"_time",i==2?"4000":"12000");config.setProperty(k+"_xp",i==2?"395":"1395");
        }
        configFile=s.getWorldPath(LevelResource.ROOT).resolve("aste-apple.properties");
        pack=s.getWorldPath(LevelResource.DATAPACK_DIR).resolve("aste-apple-recipes");
        try{
            if(Files.exists(configFile))try(var r=Files.newBufferedReader(configFile)){config.load(r);}
            ShatteredAppleItem.migrationEnabled=enabled("migration");
            writeRecipes();save();
        }catch(IOException e){throw new UncheckedIOException(e);}
    }
    static void save()throws IOException{
        Path tmp=configFile.resolveSibling("aste-apple.properties.tmp");
        try(var w=Files.newBufferedWriter(tmp)){config.store(w,"Apple Enchant");}Files.move(tmp,configFile,StandardCopyOption.REPLACE_EXISTING,StandardCopyOption.ATOMIC_MOVE);
    }
    static void writeRecipes()throws IOException{
        Path dir=pack.resolve("data/aste/recipe"); Files.createDirectories(dir);
        Files.writeString(pack.resolve("pack.mcmeta"),"{\"pack\":{\"min_format\":121,\"max_format\":121,\"description\":\"Apple Enchant recipes\"}}");
        for(String k:STATIONS){
            Path file=dir.resolve("apple_"+k+".json");
            if(!enabled(k)){recipesChanged |= Files.deleteIfExists(file);continue;}
            String item=config.getProperty(k+"_output");
            JsonObject result=new JsonObject(); if(item.equals("shattered"))result=shattered.deepCopy();else result.addProperty("id",item.contains(":")?item:"minecraft:"+item);
            var recipe=new JsonObject();recipe.addProperty("type","minecraft:"+switch(k){case "furnace"->"smelting";case "smoker"->"smoking";default->"blasting";});
            recipe.addProperty("ingredient","minecraft:enchanted_golden_apple");recipe.add("result",result);recipe.addProperty("experience",number(k+"_xp"));recipe.addProperty("cookingtime",number(k+"_time") * (k.equals("furnace") ? 1 : 2));String data=recipe.toString();
            if(!Files.exists(file)||!Files.readString(file).equals(data)){Files.writeString(file,data);recipesChanged=true;}
        }
    }
    static void reload(MinecraftServer s, CommandSourceStack src, Properties previous){
        reloading=true;var repo=s.getPackRepository();repo.reload();var ids=new LinkedHashSet<>(repo.getSelectedIds());ids.add("file/aste-apple-recipes");
        s.reloadResources(ids).whenCompleteAsync((v,err)->{
            reloading=false;
            if(err!=null){if(previous!=null){config.clear();config.putAll(previous);try{writeRecipes();save();}catch(IOException ex){throw new UncheckedIOException(ex);}}
                if(src!=null)src.sendFailure(Component.literal(err.toString()));}
            else if(src!=null && src.getEntity() instanceof ServerPlayer p) render(p,2);
        },s);
    }
    static long base(int level){
        long l=level;
        return l<=16?l*l+6*l:l<=31?(5*l*l-81*l+720)/2:(9*l*l-325*l+4440)/2;
    }
    static void tick(ServerPlayer p){
        UUID id=p.getUUID();var inv=p.getInventory();int slot=-1;
        if(p.isShiftKeyDown() && !p.isSpectator() && p.isAlive() && p.level().getBlockState(p.blockPosition()).is(Blocks.ENCHANTING_TABLE)){
            for(int i=0;i<inv.getContainerSize();i++)if(inv.getItem(i).is(Items.GOLDEN_APPLE)){slot=i;break;}
        }
        int levels=number("levels"),xp=number("xp"), remaining=p.experienceLevel-levels;
        int extra=remaining<0?0:(int)Math.round(p.experienceProgress*(base(remaining+1)-base(remaining)));
        if(slot<0 || remaining<0 || base(remaining)+extra<xp){progress.remove(id);return;}
        int count=progress.merge(id,1,Integer::sum);
        int duration=switch(config.getProperty("speed")){case "fast"->20;case "slow"->120;default->60;};
        if(count%10==0)p.level().sendParticles(net.minecraft.core.particles.ParticleTypes.ENCHANT,p.getX(),p.getY()+0.8,p.getZ(),8,.35,.4,.35,.1);
        if(count<duration)return;
        progress.remove(id);p.giveExperienceLevels(-levels);p.giveExperiencePoints(-xp);
        inv.getItem(slot).shrink(1);inv.placeItemBackInInventory(new ItemStack(Items.ENCHANTED_GOLDEN_APPLE),net.minecraft.util.Prediction.SERVER_ONLY);
        p.level().playSound(null,p.blockPosition(),net.minecraft.sounds.SoundEvents.ENCHANTMENT_TABLE_USE,net.minecraft.sounds.SoundSource.BLOCKS,1,1);
        grant(p,"ritual");
    }
    public static boolean isRecoveryRecipe(Identifier id){
        return id.getNamespace().equals("aste") && STATIONS.stream().anyMatch(k -> id.getPath().equals("apple_"+k));
    }
    public static void grant(ServerPlayer p,String path){
        var a=p.level().getServer().getAdvancements().get(Identifier.parse("aste:apple_enchant/"+path)); if(a!=null)p.getAdvancements().award(a,"done");
    }
    static int edit(CommandSourceStack src,String key,String value)throws CommandSyntaxException{
        if(reloading){src.sendFailure(Component.translatable("commands.reload.start"));return 0;}
        if(!config.containsKey(key) || key.equals("migration"))return 0;
        if(key.equals("ritual")||STATIONS.contains(key)){if(!List.of("true","false").contains(value))return 0;}
        else if(key.equals("speed")){if(!SPEEDS.contains(value))return 0;}
        else if(key.endsWith("_output")){
            if(!OUTPUTS.contains(value)){
                var id=Identifier.tryParse(value);if(id==null||BuiltInRegistries.ITEM.getOptional(id).filter(i->i!=Items.AIR).isEmpty()){src.sendFailure(Component.literal("Invalid item ID"));return 0;}value=id.toString();
            }
        }else{
            try{int n=Integer.parseInt(value);if(n<(key.endsWith("_time")?1:0)||n>(key.endsWith("_time")?32767:1000000))throw new NumberFormatException(); value=""+n;}
            catch(NumberFormatException e){src.sendFailure(Component.literal(key.endsWith("_time")?"1–32767":"0–1000000"));return 0;}
        }
        Properties old=new Properties();old.putAll(config);config.setProperty(key,value);
        boolean cooking=STATIONS.stream().anyMatch(key::startsWith);
        try{if(cooking)writeRecipes();save();}catch(IOException e){config.clear();config.putAll(old);throw new UncheckedIOException(e);}
        if(cooking)reload(src.getServer(),src,old);
        else if(src.getEntity() instanceof ServerPlayer p)render(p,1);
        return 1;
    }
    static int migrate(CommandSourceStack src) {
        config.setProperty("migration","true");
        try { save(); } catch(IOException e) { config.setProperty("migration",Boolean.toString(ShatteredAppleItem.migrationEnabled));throw new UncheckedIOException(e); }
        ShatteredAppleItem.migrationEnabled=true;
        for(var player:src.getServer().getPlayerList().getPlayers()) ShatteredAppleItem.migrateInventory(player);
        if(src.getEntity() instanceof ServerPlayer p) { render(p,2);AppleMenu.migrationNotice(p); }
        else src.sendSuccess(() -> Component.literal("Datapack item migration enabled for this world. Stored items migrate when loaded or accessed."),false);
        return 1;
    }
    static int menu(CommandSourceStack src,int page)throws CommandSyntaxException{render(src.getPlayerOrException(),page);return 1;}
    static void render(ServerPlayer p,int page){AppleMenu.show(p,page);}
}
