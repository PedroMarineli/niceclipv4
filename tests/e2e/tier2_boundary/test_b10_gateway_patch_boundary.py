import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine

class TestBoundary10GatewayPatch(unittest.TestCase):
    """Tier 2 Boundary: Gateway PATCH /api/config edge cases."""

    def setUp(self):
        self.engine = GatewayConfigEngine()

    def test_boundary_empty_patch_object(self):
        cfg, ok = self.engine.patch_config({})
        self.assertTrue(ok)
        self.assertEqual(cfg["whisper"]["default_model"], "base")

    def test_boundary_non_dict_patch_payload(self):
        cfg, ok = self.engine.patch_config("invalid_json_string")
        self.assertFalse(ok)

    def test_boundary_deeply_nested_three_levels_patch(self):
        patch = {"studio": {"default_facecam_border_color": "#FF0000"}}
        cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(cfg["studio"]["default_facecam_border_color"], "#FF0000")
        self.assertEqual(cfg["studio"]["default_caption_font"], "Montserrat")

    def test_boundary_array_override_not_merged(self):
        patch = {"llm": {"default_hashtags": ["#custom"]}}
        cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(cfg["llm"]["default_hashtags"], ["#custom"])

    def test_boundary_unknown_top_level_section_added_safely(self):
        patch = {"custom_extension": {"enabled": True}}
        cfg, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertIn("custom_extension", cfg)

if __name__ == "__main__":
    unittest.main()
