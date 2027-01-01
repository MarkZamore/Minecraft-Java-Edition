package lanmc.pauseactions.mixin;

import lanmc.pauseactions.PauseActions;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.screens.PauseScreen;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = PauseScreen.class, remap = false)
abstract class PauseScreenMixin {
    @Inject(method = "init()V", at = @At("TAIL"))
    private void lanmc$init(CallbackInfo ci) {
        PauseActions.onScreenInit((PauseScreen) (Object) this);
    }

    @Inject(method = "extractRenderState", at = @At("HEAD"))
    private void lanmc$refresh(GuiGraphicsExtractor graphics, CallbackInfo ci) {
        PauseActions.onScreenRender((PauseScreen) (Object) this);
    }
}
