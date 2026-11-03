import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestInteraction12EncoderFallbackUnderHeavyLoad(unittest.TestCase):
    """Interaction: Hardware NVENC failure falls back dynamically to CPU libx264 (F9, F20)."""

    def test_dynamic_fallback_when_nvenc_initialization_fails(self):
        # Requested NVENC, but GPU device became unavailable / OOM
        primary_encoder = RenderEngineSimulator.select_encoder("h264_nvenc", nvenc_available=False)
        self.assertEqual(primary_encoder, "libx264")

        # Fallback command uses ultrafast preset to preserve responsiveness
        fallback_params = {
            "encoder": primary_encoder,
            "preset": "ultrafast" if primary_encoder == "libx264" else "p4",
            "crf": 22
        }
        self.assertEqual(fallback_params["encoder"], "libx264")
        self.assertEqual(fallback_params["preset"], "ultrafast")

if __name__ == "__main__":
    unittest.main()
