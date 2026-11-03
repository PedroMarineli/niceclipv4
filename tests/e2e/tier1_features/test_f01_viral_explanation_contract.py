import unittest
from tests.e2e.common.contracts import ViralExplanation

class TestFeature01ViralExplanationContract(unittest.TestCase):
    """Feature 1: ViralExplanation Contract in models."""

    def test_viral_explanation_fields_present(self):
        exp = ViralExplanation(
            acoustic_energy_percent=88.5,
            visual_motion_percent=74.2,
            speech_triggers=["clutch", "headshot"],
            explanation_summary="Momento de alta tensão com pico acústico."
        )
        self.assertEqual(exp.acoustic_energy_percent, 88.5)
        self.assertEqual(exp.visual_motion_percent, 74.2)
        self.assertEqual(exp.speech_triggers, ["clutch", "headshot"])
        self.assertIn("alta tensão", exp.explanation_summary)

    def test_viral_explanation_camel_case_serialization(self):
        exp = ViralExplanation(85.0, 60.0, ["gg"], "Excelente jogada")
        d = exp.to_dict(camel=True)
        self.assertIn("acousticEnergyPercent", d)
        self.assertIn("visualMotionPercent", d)
        self.assertIn("speechTriggers", d)
        self.assertIn("explanationSummary", d)
        self.assertEqual(d["acousticEnergyPercent"], 85.0)

    def test_viral_explanation_snake_case_deserialization(self):
        raw = {
            "acoustic_energy_percent": 92.4,
            "visual_motion_percent": 81.0,
            "speech_triggers": ["ace", "penta"],
            "explanation_summary": "Penta kill insano"
        }
        exp = ViralExplanation.from_dict(raw)
        self.assertEqual(exp.acoustic_energy_percent, 92.4)
        self.assertEqual(exp.visual_motion_percent, 81.0)
        self.assertEqual(exp.speech_triggers, ["ace", "penta"])
        self.assertEqual(exp.explanation_summary, "Penta kill insano")

    def test_viral_explanation_percentage_clamping(self):
        raw = {
            "acousticEnergyPercent": 150.0,
            "visualMotionPercent": -25.0,
            "speechTriggers": [],
            "explanationSummary": "Limites testados"
        }
        exp = ViralExplanation.from_dict(raw)
        self.assertEqual(exp.acoustic_energy_percent, 100.0)
        self.assertEqual(exp.visual_motion_percent, 0.0)

    def test_viral_explanation_speech_triggers_list_type(self):
        raw = {
            "acousticEnergyPercent": 50.0,
            "visualMotionPercent": 50.0,
            "speechTriggers": None,
            "explanationSummary": "Fallback de lista"
        }
        exp = ViralExplanation.from_dict(raw)
        self.assertIsInstance(exp.speech_triggers, list)
        self.assertEqual(len(exp.speech_triggers), 0)

if __name__ == "__main__":
    unittest.main()
