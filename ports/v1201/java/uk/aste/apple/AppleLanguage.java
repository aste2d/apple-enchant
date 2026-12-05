package uk.aste.apple;
import java.util.*;
import net.minecraft.server.level.ServerPlayer;
public final class AppleLanguage {
 private static final Map<ServerPlayer,String> LANG=Collections.synchronizedMap(new WeakHashMap<>());
 public static void set(ServerPlayer p,String lang){LANG.put(p,lang);}
 public static String get(ServerPlayer p){return LANG.getOrDefault(p,"en_us");}
}
