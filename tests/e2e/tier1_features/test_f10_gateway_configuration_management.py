import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine

class TestFeature10GatewayConfigurationManagement(unittest.TestCase):
    """Feature 10: Gateway Configuration Management (PATCH /api/config merge)."""

    def setUp(self):
        self.engine = GatewayConfigEngine()

    def test_get_config_returns_all_subsystems(self):
        cfg = self.engine.get_config()
        self.assertIn("llm", cfg)
        self.assertIn("whisper", cfg)
        self.assertIn("ingest", cfg)
        self.assertIn("curator", cfg)
        self.assertIn("studio", cfg)

    def test_patch_config_merges_partial_whisper(self):
        patch = {"whisper": {"default_model": "small", "device_preference": "cpu"}}
        new_cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(new_cfg["whisper"]["default_model"], "small")
        self.assertEqual(new_cfg["whisper"]["device_preference"], "cpu")
        # Language should still be preserved
        self.assertEqual(new_cfg["whisper"]["language"], "pt")

    def test_patch_config_merges_partial_curator(self):
        patch = {"curator": {"min_clip_duration": 30.0, "tier_s_threshold": 80.0}}
        new_cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(new_cfg["curator"]["min_clip_duration"], 30.0)
        self.assertEqual(new_cfg["curator"]["tier_s_threshold"], 80.0)
        # Content mode preserved
        self.assertEqual(new_cfg["curator"]["content_mode"], "gaming_action")

    def test_patch_config_merges_partial_studio(self):
        patch = {"studio": {"preferred_encoder": "libx264"}}
        new_cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(new_cfg["studio"]["preferred_encoder"], "libx264")

    def test_patch_config_preserves_untouched_fields(self):
        patch = {"llm": {"provider": "disabled"}}
        new_cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(new_cfg["llm"]["provider"], "disabled")
        self.assertEqual(new_cfg["whisper"]["default_model"], "base")
        self.assertEqual(new_cfg["ingest"]["max_resolution"], "1080p")

if __name__ == "__main__":
    unittest.main()
