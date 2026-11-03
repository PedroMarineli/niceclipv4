import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestBoundary20Encoder(unittest.TestCase):
    """Tier 2 Boundary: Video encoder fallback edge cases."""

    def test_boundary_unknown_encoder_falls_back_to_libx264(self):
        resolved = RenderEngineSimulator.select_encoder("hevc_amf", nvenc_available=False)
        self.assertEqual(resolved, "libx264")

    def test_boundary_empty_encoder_string_falls_back_to_libx264(self):
        resolved = RenderEngineSimulator.select_encoder("", nvenc_available=False)
        self.assertEqual(resolved, "libx264")

    def test_boundary_nvenc_requested_but_nvidia_smi_fails(self):
        resolved = RenderEngineSimulator.select_encoder("h264_nvenc", nvenc_available=False)
        self.assertEqual(resolved, "libx264")

    def test_boundary_encoder_case_insensitivity(self):
        resolved = RenderEngineSimulator.select_encoder("H264_NVENC", nvenc_available=True)
        self.assertEqual(resolved, "h264_nvenc")

    def test_boundary_cpu_environment_force_override(self):
        resolved = RenderEngineSimulator.select_encoder("libx264", nvenc_available=True)
        self.assertEqual(resolved, "libx264")

if __name__ == "__main__":
    unittest.main()
