import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestFeature20ResilientEncoderSelection(unittest.TestCase):
    """Feature 20: Resilient Encoder Selection (GPU NVENC with CPU libx264 Fallback)."""

    def test_nvenc_selected_when_available(self):
        encoder = RenderEngineSimulator.select_encoder(requested_engine="h264_nvenc", nvenc_available=True)
        self.assertEqual(encoder, "h264_nvenc")

    def test_fallback_to_libx264_when_nvenc_unavailable(self):
        encoder = RenderEngineSimulator.select_encoder(requested_engine="h264_nvenc", nvenc_available=False)
        self.assertEqual(encoder, "libx264")

    def test_auto_selects_nvenc_if_gpu_present(self):
        encoder = RenderEngineSimulator.select_encoder(requested_engine="auto", nvenc_available=True)
        self.assertEqual(encoder, "h264_nvenc")

    def test_auto_selects_libx264_if_gpu_absent(self):
        encoder = RenderEngineSimulator.select_encoder(requested_engine="auto", nvenc_available=False)
        self.assertEqual(encoder, "libx264")

    def test_libx264_explicit_preference_honored(self):
        encoder = RenderEngineSimulator.select_encoder(requested_engine="libx264", nvenc_available=True)
        self.assertEqual(encoder, "libx264")

if __name__ == "__main__":
    unittest.main()
