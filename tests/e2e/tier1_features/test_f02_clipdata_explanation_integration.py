import unittest
from tests.e2e.common.contracts import ClipData, ViralExplanation, validate_clip_data_contract

class TestFeature02ClipDataExplanationIntegration(unittest.TestCase):
    """Feature 2: ClipData Explanation Integration & Deprecation of Clickbait Fields."""

    def test_clipdata_includes_explanation_field(self):
        exp = ViralExplanation(75.0, 65.0, ["clutch"], "Belo clutch")
        clip = ClipData(
            clip_id="clip_001",
            start_sec=10.0,
            end_sec=40.0,
            viral_score=85.0,
            explanation=exp
        )
        self.assertIsNotNone(clip.explanation)
        self.assertEqual(clip.explanation.acoustic_energy_percent, 75.0)

    def test_clipdata_roundtrip_camel_and_snake(self):
        exp = ViralExplanation(80.0, 70.0, ["morri"], "Momento tenso")
        clip = ClipData("clip_002", 0.0, 30.0, 90.0, exp, audio_offset_sec=0.25)
        
        camel_dict = clip.to_dict(camel=True)
        self.assertIn("explanation", camel_dict)
        self.assertIn("audioOffsetSec", camel_dict)
        
        snake_dict = clip.to_dict(camel=False)
        self.assertIn("explanation", snake_dict)
        self.assertIn("audio_offset_sec", snake_dict)

        restored = ClipData.from_dict(camel_dict)
        self.assertEqual(restored.clip_id, "clip_002")
        self.assertEqual(restored.explanation.speech_triggers, ["morri"])
        self.assertEqual(restored.audio_offset_sec, 0.25)

    def test_clipdata_duration_auto_calculation(self):
        exp = ViralExplanation(50.0, 50.0, [], "Sem triggers")
        clip = ClipData("clip_003", 15.5, 45.5, 80.0, exp)
        self.assertEqual(clip.duration_sec, 30.0)

    def test_clipdata_contract_validation_passes(self):
        exp = ViralExplanation(88.0, 72.0, ["capa"], "Highlight")
        clip = ClipData("clip_004", 10.0, 35.0, 88.0, exp)
        valid, err = validate_clip_data_contract(clip.to_dict(camel=True))
        self.assertTrue(valid, f"Contract validation failed: {err}")

    def test_clipdata_contract_validation_fails_when_explanation_missing(self):
        bad_data = {
            "clipId": "bad_clip",
            "viralScore": 90.0,
            "startSec": 0.0,
            "endSec": 20.0
            # Missing explanation
        }
        valid, err = validate_clip_data_contract(bad_data)
        self.assertFalse(valid)
        self.assertIn("explanation", err.lower())

if __name__ == "__main__":
    unittest.main()
