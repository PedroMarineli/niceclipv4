import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine
from tests.e2e.common.curator_harness import derive_viral_explanation

class TestInteraction10OfflineOllamaWithHeuristicCurator(unittest.TestCase):
    """Interaction: Offline/Disabled Ollama Toggle (F11) -> Pure Heuristic ViralScorer Execution (F3)."""

    def test_curator_generates_factual_explanation_without_llm(self):
        engine = GatewayConfigEngine()
        # Disable LLM in config
        engine.patch_config({"llm": {"provider": "disabled"}})
        cfg = engine.get_config()
        self.assertEqual(cfg["llm"]["provider"], "disabled")

        # Curator derives explanation purely heuristically from acoustic, motion, and keyword analysis
        exp = derive_viral_explanation(
            rms_peak=0.85,
            max_stream_rms=1.00,
            motion_score=0.70,
            raw_transcript="gg ganhamos clutch lindo",
            climax_sec=60.0
        )
        self.assertEqual(exp.acoustic_energy_percent, 85.0)
        self.assertEqual(exp.visual_motion_percent, 70.0)
        self.assertIn("clutch", exp.speech_triggers)
        self.assertIn("gg", exp.speech_triggers)
        self.assertIn("01:00", exp.explanation_summary)

if __name__ == "__main__":
    unittest.main()
