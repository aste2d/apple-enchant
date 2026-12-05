package uk.aste.apple;
import java.util.List;
import net.minecraft.network.chat.*;
import net.minecraft.ChatFormatting;
import net.minecraft.server.level.ServerPlayer;
import static uk.aste.apple.AppleEnchant.*;

final class AppleMenu {
    private final ServerPlayer p;
    private final int lang;
    private AppleMenu(ServerPlayer p){
        this.p=p;String l=p.clientInformation().language();lang=l.startsWith("ja")?3:List.of("zh_tw","zh_hk","lzh").contains(l)?2:l.startsWith("zh")?1:0;
    }
    String t(String... values){return values[lang];}
    void line(Component c){p.sendSystemMessage(c);}
    MutableComponent name(String text){return Component.literal(text+" ").withColor(0x94c9ff);}
    MutableComponent button(String text,String cmd,boolean selected,boolean input){
        return Component.literal("["+(selected?"✓ ":"")+text+"]").withStyle(s->s.withColor(selected?0x5ef2ef:0xffffff).withUnderlined(true)
            .withClickEvent(input?new ClickEvent.SuggestCommand(cmd):new ClickEvent.RunCommand(cmd)));
    }
    void heading(String s){line(Component.literal(s).withStyle(ChatFormatting.LIGHT_PURPLE,ChatFormatting.BOLD));}
    void toggle(String label,String key){line(name(label).append(button(t("Enable","启用","啟用","有効"),EDIT+key+" true",enabled(key),false)).append(" ")
        .append(button(t("Disable","关闭","關閉","無効"),EDIT+key+" false",!enabled(key),false)));}
    void numeric(String label,String key){line(name("  "+label).append(button(config.getProperty(key)+" ✎",EDIT+key+" ",false,true)));}
    void choices(String label,String key,List<String> ids,String[] labels,boolean custom){
        var row=name("  "+label);String current=config.getProperty(key);
        for(int i=0;i<ids.size();i++){var id=ids.get(i);row.append(button(labels[i],EDIT+key+" "+id,id.equals(current),false)).append(" ");}
        if(custom)row.append(button(ids.contains(current)?t("Custom","自定义","自訂","カスタム"):current,EDIT+key+" ",!ids.contains(current),true));
        line(row);
    }
    static void show(ServerPlayer p,int page){new AppleMenu(p).page(page);}
    static void migrationNotice(ServerPlayer p) {
        var menu=new AppleMenu(p);
        menu.line(Component.literal(menu.t(
            "World-wide item migration enabled. Stored items migrate when loaded or accessed.",
            "已启用全存档物品迁移。储存中的物品将在载入或访问时转换。",
            "已啟用全存檔物品遷移。儲存中的物品將在載入或存取時轉換。",
            "ワールド全体のアイテム移行を有効にしました。保存されたアイテムは読み込み時に変換されます。"
        )).withStyle(ChatFormatting.GRAY));
    }
    void page(int page){
        // Match the /aste settings directory when opening or redrawing a page.
        line(Component.literal("\n".repeat(20)));
        heading("Apple Enchant");
        if(!p.level().getServer().getPlayerList().isOp(p.nameAndId())){line(name(t("OPs Only","仅限 OP","僅限 OP","OP のみ")));return;}
        if(page==1){
            toggle(t("Golden Apple Enchanting","金苹果附魔","金蘋果附魔","金のリンゴのエンチャント"),"ritual");
            numeric(t("XP cost (points)","消耗经验点","消耗經驗點","消費経験値"),"xp");
            numeric(t("Level cost","消耗等级","消耗等級","消費レベル"),"levels");
            choices(t("Enchanting speed","附魔速度","附魔速度","エンチャント速度"),"speed",SPEEDS,new String[]{t("Fast","快速","快速","速い"),t("Normal","标准","標準","標準"),t("Slow","慢速","慢速","遅い")},false);
        }else{
            heading(t("Experience Recovery","经验回收","經驗回收","経験値の回収"));
            for(String k:STATIONS){
                String label=switch(k){case "furnace"->t("Furnace","熔炉","熔爐","かまど");case "smoker"->t("Smoker","烟熏炉","煙燻爐","燻製器");default->t("Blast Furnace","高炉","高爐","溶鉱炉");};
                toggle(label,k);
                choices(t("Output","产物","產物","完成品"),k+"_output",OUTPUTS,new String[]{t("Shattered Golden Apple","破碎金苹果","破碎金蘋果","砕けた金のリンゴ"),t("Golden Apple","金苹果","金蘋果","金のリンゴ"),t("Gold Nugget","金粒","金粒","金塊"),t("Apple","苹果","蘋果","リンゴ")},true);
                numeric(t("Cook time (ticks)","加工时长（刻）","加工時長（刻）","加工時間（ティック）"),k+"_time");
                numeric(t("XP returned (points)","返还经验点","返還經驗點","回収経験値"),k+"_xp");
            }
        }
        if(page==2) {
            line(Component.empty());
            line(button(t("Migrate datapack item","迁移数据包物品","遷移資料包物品","データパックのアイテムを移行"),"/aste apple_migrate",false,false)
                .withStyle(style -> style.withHoverEvent(new HoverEvent.ShowText(Component.literal(t(
                    "Convert legacy Apple Enchant items throughout this world. Includes containers, nested storage, drops and offline inventories as they load. Ordinary items are unchanged.",
                    "转换本存档中的旧版 Apple Enchant 物品。容器、嵌套储物、掉落物与离线玩家物品会在载入或访问时迁移，普通物品不受影响。",
                    "轉換本存檔中的舊版 Apple Enchant 物品。容器、巢狀儲物、掉落物與離線玩家物品會在載入或存取時遷移，普通物品不受影響。",
                    "このワールドの旧 Apple Enchant アイテムを変換します。コンテナ、入れ子の収納、ドロップ、オフラインプレイヤーの所持品も読み込み時に移行します。通常のアイテムは変更しません。"))))));
        }
        line(button(page==1?"2/2 ▶":"◀ 1/2",MENU+(3-page),false,false).append("  ").append(button(t("Directory","目录","目錄","一覧"),"/aste settings",false,false)));
    }
}
