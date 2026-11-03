import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine

class TestBoundary11SettingsPropagation(unittest.TestCase):
    """Tier 2 Boundary: Settings propagation boundary conditions."""

    def setUp(self):
        self.engine = GatewayConfigEngine()

    def test_boundary_rapid_sequential_patches(self):
        for model in ["tiny", "small", "medium", "base"]:
            cfg, ok = self.engine.patch_config({"whisper": {"default_model": model}})
            self.assertTrue(ok)
            self.assertEqual(cfg["whisper"]["default_model"], model)

    def test_boundary_conflicting_encoder_preference(self):
        self.engine.patch_config({"studio": {"preferred_encoder": "h264_nvenc"}})
        # On CPU-only diagnostics, recommended encoder should remain libx264
        diag = self.engine.get_diagnostics(gpu_available=False)
        self.assertEqual(diag["recommended_encoder"], "libx264")

    def test_boundary_empty_llm_provider(self):
        self.engine.patch_config({"llm": {"provider": ""}})
        diag = self.engine.get_diagnostics()
        self.assertEqual(diag["active_llm_provider"], "")

    def test_boundary_disabled_llm_zero_latency(self):
        self.engine.patch_config({"llm": {"provider": "disabled"}})
        diag = self.engine.get_diagnostics()
        self.assertFalse(diag["llm_online"])

    def test_boundary_diagnostics_handles_missing_fields(self):
        diag = self.engine.get_diagnostics(gpu_available=False, cuda_version=None)
        self.assertIsNone(diag["cuda_version"])
        self.assertIsNone(diag["gpu_device_name"])

if __name__ == "__main__":
    unittest.main()
