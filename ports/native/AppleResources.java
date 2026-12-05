package uk.aste.apple;

import java.io.*;
import java.nio.file.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;
import java.util.zip.*;
import io.netty.buffer.*;
import io.netty.channel.*;
import io.netty.handler.codec.ByteToMessageDecoder;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.common.ClientboundResourcePackPushPacket;
import net.minecraft.server.level.ServerPlayer;

/** Optional pack, served on the existing Minecraft TCP listener. No extra public port. */
public final class AppleResources {
    private static final Map<Connection,String> ADDRESSES=Collections.synchronizedMap(new WeakHashMap<>());
    private static byte[] pack;
    private static String hash,path,forcedUrl="";
    private static boolean enabled=true;
    private static final UUID PACK_ID=UUID.nameUUIDFromBytes("aste:apple_enchant/resources".getBytes(StandardCharsets.UTF_8));
    public static void initialize() {
        try {
            Path config=Path.of("config/aste-apple-resources.properties");
            var properties=new Properties();properties.setProperty("enabled","true");properties.setProperty("public_url","");
            if(Files.exists(config))try(var r=Files.newBufferedReader(config)){properties.load(r);}
            else {Files.createDirectories(config.getParent());try(var w=Files.newBufferedWriter(config)){properties.store(w,"Optional Apple Enchant pack. public_url overrides the inferred URL for proxies.");}}
            enabled=Boolean.parseBoolean(properties.getProperty("enabled"));forcedUrl=properties.getProperty("public_url","");
            var bytes=new ByteArrayOutputStream();
            try(var zip=new ZipOutputStream(bytes)) {
                write(zip,"pack.mcmeta",("{\"pack\":{\"pack_format\":@RESOURCE_FORMAT@,\"min_format\":@RESOURCE_FORMAT@,\"max_format\":[@RESOURCE_FORMAT@,99],\"description\":\"Apple Enchant\"}}").getBytes(StandardCharsets.UTF_8));
                for(String file:List.of("assets/aste/textures/item/shattered_golden_apple.png","assets/aste/models/item/shattered_golden_apple.json","assets/aste/items/shattered_golden_apple.json","assets/aste/lang/en_us.json","assets/aste/lang/zh_cn.json","assets/aste/lang/zh_tw.json","assets/aste/lang/ja_jp.json","assets/aste/lang/zh_hk.json","assets/aste/lang/zh_sg.json","assets/aste/lang/en_gb.json","assets/aste/lang/en_au.json","assets/aste/lang/en_ca.json","assets/aste/lang/en_nz.json")) {
                    try(var stream=AppleResources.class.getResourceAsStream("/"+file)){if(stream!=null)write(zip,file,stream.readAllBytes());}
                }
                // The model ID always exists without the pack; only tagged apples get our texture.
                String model="{\"model\":{\"type\":\"minecraft:select\",\"property\":\"minecraft:custom_model_data\",\"index\":0,\"cases\":[{\"when\":\"aste:shattered_golden_apple\",\"model\":{\"type\":\"minecraft:model\",\"model\":\"aste:item/shattered_golden_apple\"}}],\"fallback\":{\"type\":\"minecraft:model\",\"model\":\"minecraft:item/glistering_melon_slice\"}}}";
                write(zip,"assets/minecraft/items/glistering_melon_slice.json",model.getBytes(StandardCharsets.UTF_8));
            }
            pack=bytes.toByteArray();hash=HexFormat.of().formatHex(MessageDigest.getInstance("SHA-1").digest(pack));path="/aste/apple-enchant/"+hash+".zip";
        } catch(Exception e){throw new IllegalStateException("Cannot initialize Apple Enchant resource pack",e);}
    }
    private static void write(ZipOutputStream zip,String name,byte[] content)throws IOException {var entry=new ZipEntry(name);entry.setTime(0);zip.putNextEntry(entry);zip.write(content);zip.closeEntry();}
    public static void remember(Connection connection,String host,int port) {
        host=host.split("\u0000",2)[0];
        if(host.matches("[a-zA-Z0-9._:-]+")) ADDRESSES.put(connection,"http://"+(host.contains(":")?"["+host+"]":host)+":"+port+path);
    }
    public static void offer(Connection connection,ServerPlayer player) {
        if(!enabled)return;
        String url=forcedUrl.isBlank()?ADDRESSES.get(connection):forcedUrl;
        if(url!=null)player.connection.send(new ClientboundResourcePackPushPacket(PACK_ID,url,hash,false,Optional.empty()));
    }
    public static void install(ChannelPipeline pipeline) {
        if(!enabled || pack==null || pipeline.get("aste_apple_http")!=null)return;
        pipeline.addFirst("aste_apple_http",new ByteToMessageDecoder() {
            protected void decode(ChannelHandlerContext ctx,ByteBuf buf,List<Object> out) {
                if(buf.readableBytes()<4)return;
                int first=buf.getInt(buf.readerIndex());
                if(first==0x47455420 || first==0x48454144) {
                    if(buf.readableBytes()>8192){ctx.close();return;}
                    String request=buf.toString(buf.readerIndex(),buf.readableBytes(),StandardCharsets.US_ASCII);
                    if(!request.contains("\r\n\r\n"))return;
                    String[] line=request.substring(0,request.indexOf("\r\n")).split(" ");
                    boolean found=line.length==3 && line[1].equals(path) && (line[0].equals("GET")||line[0].equals("HEAD"));
                    byte[] body=found && line[0].equals("GET")?pack:new byte[0];
                    String header="HTTP/1.1 "+(found?"200 OK":"404 Not Found")+"\r\nContent-Type: application/zip\r\nContent-Length: "+(found?pack.length:0)+"\r\nConnection: close\r\n\r\n";
                    buf.skipBytes(buf.readableBytes());
                    ctx.writeAndFlush(Unpooled.wrappedBuffer(header.getBytes(StandardCharsets.US_ASCII),body)).addListener(ChannelFutureListener.CLOSE);
                    return;
                }
                ctx.pipeline().remove(this);
            }
        });
    }
}
