package uk.aste.apple.mixin;
import com.mojang.brigadier.CommandDispatcher;
import net.minecraft.commands.*;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import uk.aste.apple.AppleEnchant;
@Mixin(Commands.class)
abstract class NativeCommandsMixin {
    @Shadow @Final private CommandDispatcher<CommandSourceStack> dispatcher;
    @Inject(method="<init>",at=@At("RETURN"))
    private void apple$commands(CallbackInfo ci){AppleEnchant.registerCommands(dispatcher);}
}
