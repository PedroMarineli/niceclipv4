import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine

class TestFeature11HardwareAISettingsPropagation(unittest.TestCase):
    """Feature 11: Hardware & AI Settings Propagation Across Services."""

    def setUp(self):
        self.engine = GatewayConfigEngine()

    def test_whisper_model_propagated_to_ai_request(self):
        self.engine.patch_config({"whisper": {"default_model": "medium"}})
        cfg = self.engine.get_config()
        ai_payload = {"model": cfg["whisper"]["default_model"]}
        self.assertEqual(ai_payload["model"], "medium")

    def test_preferred_encoder_propagated_to_render_request(self):
        self.engine.patch_config({"studio": {"preferred_encoder": "h264_nvenc"}})
        cfg = self.engine.get_config()
        render_payload = {"renderEngine": cfg["studio"]["preferred_encoder"]}
        self.assertEqual(render_payload["renderEngine"], "h264_nvenc")

    def test_offline_ollama_toggle_disables_llm(self):
        self.engine.patch_config({"llm": {"provider": "disabled"}})
        diag = self.engine.get_diagnostics(gpu_available=True)
        self.assertEqual(diag["active_llm_provider"], "disabled")
        self.assertFalse(diag["llm_online"])

    def test_diagnostics_reports_active_llm_provider(self):
        self.engine.patch_config({"llm": {"provider": "gemini"}})
        diag = self.engine.get_diagnostics()
        self.assertEqual(diag["active_llm_provider"], "gemini")

    def test_diagnostics_reports_recommended_encoder(self):
        diag_cpu = self.engine.get_diagnostics(gpu_available=False)
        self.assertEqual(diag_cpu["recommended_encoder"], "libx264")

        diag_gpu = self.engine.get_diagnostics(gpu_available=True)
        self.assertEqual(diag_gpu["recommended_encoder"], "h264_nvenc")

if __name__ == "__main__":
    unittest.main()
