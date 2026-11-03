import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestInteraction06HardwareSettingsModalToEncoder(unittest.TestCase):
    """Interaction: Hardware Settings Modal (F17) -> Gateway Propagation (F11) -> Encoder Selection (F20)."""

    def test_settings_modal_change_propagates_to_render_execution(self):
        engine = GatewayConfigEngine()
        
        # User in Studio Modal changes preferred encoder to 'h264_nvenc'
        engine.patch_config({"studio": {"preferred_encoder": "h264_nvenc"}})
        cfg = engine.get_config()

        # On a system with no NVENC GPU, render engine gracefully falls back to libx264
        selected = RenderEngineSimulator.select_encoder(
            requested_engine=cfg["studio"]["preferred_encoder"],
            nvenc_available=False
        )
        self.assertEqual(selected, "libx264")

        # On a system with NVENC GPU, it selects h264_nvenc
        selected_gpu = RenderEngineSimulator.select_encoder(
            requested_engine=cfg["studio"]["preferred_encoder"],
            nvenc_available=True
        )
        self.assertEqual(selected_gpu, "h264_nvenc")

if __name__ == "__main__":
    unittest.main()
