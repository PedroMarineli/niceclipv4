import unittest
from tests.e2e.common.contracts import ClipData, ViralExplanation, validate_clip_data_contract

class TestBoundary02ClipData(unittest.TestCase):
    """Tier 2 Boundary: ClipData limits and edge validations."""

    def test_boundary_zero_duration_clip(self):
        exp = ViralExplanation(0.0, 0.0, [], "")
        clip = ClipData("c_zero", 10.0, 10.0, 0.0, exp)
        self.assertEqual(clip.duration_sec, 0.0)

    def test_boundary_empty_caption_and_effects_arrays(self):
        exp = ViralExplanation(50.0, 50.0, [], "Vazio")
        clip = ClipData("c_empty", 0.0, 15.0, 50.0, exp, captions=[], effects=[])
        self.assertEqual(len(clip.captions), 0)
        self.assertEqual(len(clip.effects), 0)

    def test_boundary_audio_offset_at_limits(self):
        exp = ViralExplanation(50.0, 50.0, [], "Offset")
        clip_neg = ClipData("c_neg", 0.0, 20.0, 70.0, exp, audio_offset_sec=-2.000)
        clip_pos = ClipData("c_pos", 0.0, 20.0, 70.0, exp, audio_offset_sec=6.000)
        self.assertEqual(clip_neg.audio_offset_sec, -2.0)
        self.assertEqual(clip_pos.audio_offset_sec, 6.0)

    def test_boundary_missing_non_required_fields(self):
        raw = {
            "clipId": "c_min",
            "startSec": 5.0,
            "endSec": 25.0,
            "viralScore": 80.0,
            "explanation": {
                "acousticEnergyPercent": 80.0,
                "visualMotionPercent": 70.0,
                "speechTriggers": [],
                "explanationSummary": "OK"
            }
        }
        valid, err = validate_clip_data_contract(raw)
        self.assertTrue(valid)

    def test_boundary_extreme_timestamps_over_4_hours(self):
        exp = ViralExplanation(60.0, 50.0, ["fim"], "Clip no final da live")
        clip = ClipData("c_late", 14400.0, 14430.0, 75.0, exp)  # 4 hours in
        self.assertEqual(clip.start_sec, 14400.0)
        self.assertEqual(clip.duration_sec, 30.0)

if __name__ == "__main__":
    unittest.main()
