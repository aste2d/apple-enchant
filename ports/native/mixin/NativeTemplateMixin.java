package uk.aste.apple.mixin;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.world.item.ItemStackTemplate;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.NativeItems;
@Mixin(ItemStackTemplate.class)
abstract class NativeTemplateMixin {
    @Shadow @Final @Mutable public static StreamCodec<RegistryFriendlyByteBuf,ItemStackTemplate> STREAM_CODEC;
    @Inject(method="<clinit>",at=@At("TAIL"))
    private static void apple$template(CallbackInfo ci) {
        var delegate=STREAM_CODEC;
        STREAM_CODEC=new StreamCodec<>() {
            public ItemStackTemplate decode(RegistryFriendlyByteBuf buf) {return ItemStackTemplate.fromNonEmptyStack(NativeItems.server(delegate.decode(buf).create()));}
            public void encode(RegistryFriendlyByteBuf buf,ItemStackTemplate template) {
                NativeItems.begin();try {delegate.encode(buf,ItemStackTemplate.fromNonEmptyStack(NativeItems.wire(template.create())));}finally{NativeItems.end();}
            }
        };
    }
}
