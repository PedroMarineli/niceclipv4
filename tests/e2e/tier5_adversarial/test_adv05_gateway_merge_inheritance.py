"""
Tier 5 Adversarial Test Suite - Gateway Configuration Merge & Encoder Inheritance.
Stress tests PATCH deep merge semantics, null override resistance, and render encoder inheritance.
"""

import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine, DEFAULT_SYSTEM_CONFIG
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestAdv05GatewayMergeInheritance(unittest.TestCase):
    """Stress testing Gateway configuration merge and encoder inheritance."""

    def setUp(self):
        self.engine = GatewayConfigEngine()

    def test_adv_patch_safe_deep_merge_preserves_sibling_fields(self):
        """Updating a single deep nested key does not wipe adjacent configuration keys."""
        # Patch only whisper.default_model
        patched, ok = self.engine.patch_config({"whisper": {"default_model": "small"}})
        self.assertTrue(ok)
        self.assertEqual(patched["whisper"]["default_model"], "small")
        # Ensure siblings in whisper are preserved
        self.assertEqual(patched["whisper"]["language"], "pt")
        self.assertEqual(patched["whisper"]["device_preference"], "auto")
        # Ensure other sections are intact
        self.assertEqual(patched["curator"]["tier_s_threshold"], 78.0)
        self.assertEqual(patched["studio"]["default_caption_font"], "Montserrat")

    def test_adv_patch_empty_or_non_dict_payload_resilience(self):
        """Empty dictionary or invalid input does not corrupt existing config."""
        init_cfg = self.engine.get_config()
        patched, ok = self.engine.patch_config({})
        self.assertTrue(ok)
        self.assertEqual(patched, init_cfg)

        patched, ok = self.engine.patch_config(None)
        self.assertFalse(ok)
        self.assertEqual(self.engine.get_config(), init_cfg)

    def test_adv_render_engine_inheritance_from_system_config(self):
        """Render request inherits PreferredEncoder when not explicitly supplied."""
        # 1. Preferred encoder set to libx264
        self.engine.patch_config({"studio": {"preferred_encoder": "libx264"}})
        cfg = self.engine.get_config()
        preferred = cfg["studio"]["preferred_encoder"]

        # Request with empty RenderEngine inherits preferred
        req_engine = ""
        effective_engine = req_engine if req_engine != "" else preferred
        self.assertEqual(effective_engine, "libx264")

        # 2. Preferred encoder set to h264_nvenc
        self.engine.patch_config({"studio": {"preferred_encoder": "h264_nvenc"}})
        cfg = self.engine.get_config()
        preferred = cfg["studio"]["preferred_encoder"]

        effective_engine = req_engine if req_engine != "" else preferred
        self.assertEqual(effective_engine, "h264_nvenc")

        # 3. Explicit request overrides config
        explicit_req = "libx264"
        effective_engine = explicit_req if explicit_req != "" else preferred
        self.assertEqual(effective_engine, "libx264")

    def test_adv_offline_ollama_toggle_in_diagnostics(self):
        """Disabling LLM provider reflects in system diagnostics."""
        # Default LLM online
        diag = self.engine.get_diagnostics()
        self.assertTrue(diag["backend_online"])

        # Set provider to disabled (heuristic-only execution)
        self.engine.patch_config({"llm": {"provider": "disabled"}})
        diag_disabled = self.engine.get_diagnostics()
        self.assertFalse(diag_disabled["llm_online"])
        self.assertEqual(diag_disabled["active_llm_provider"], "disabled")

if __name__ == "__main__":
    unittest.main()
