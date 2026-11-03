"""
Tier 5 Adversarial Test Suite - Package Models & Contracts Edge Cases.
Stress tests unmarshaling, boundary floats, nil triggers, and dual-schema payloads.
"""

import unittest
import json
from tests.e2e.common.contracts import (
    ViralExplanation,
    ClipData,
    CaptionWord,
    FacecamBox,
    validate_clip_data_contract
)

class TestAdv01ModelsContracts(unittest.TestCase):
    """Stress testing models and contracts under adversarial inputs."""

    def test_adv_mixed_camel_and_snake_keys_in_single_payload(self):
        """Mixed camelCase and snake_case in the same JSON object."""
        payload = {
            "clip_id": "clip_adv_01",
            "jobId": "job_adv_01",
            "start_sec": 5.0,
            "endSec": 35.0,
            "viral_score": 92.5,
            "tier": "S",
            "rawVideoUrl": "http://localhost:8000/media/test.mp4",
            "explanation": {
                "acoustic_energy_percent": 84.5,
                "visualMotionPercent": 66.2,
                "speech_triggers": ["clutch", "ace"],
                "explanationSummary": "Mixed key validation"
            }
        }
        clip = ClipData.from_dict(payload)
        self.assertEqual(clip.clip_id, "clip_adv_01")
        self.assertEqual(clip.start_sec, 5.0)
        self.assertEqual(clip.end_sec, 35.0)
        self.assertEqual(clip.duration_sec, 30.0)
        self.assertEqual(clip.explanation.acoustic_energy_percent, 84.5)
        self.assertEqual(clip.explanation.visual_motion_percent, 66.2)
        self.assertEqual(clip.explanation.speech_triggers, ["clutch", "ace"])

    def test_adv_boundary_floats_clamping(self):
        """Boundary floats: negative, zero, 100.0, and >100.0."""
        # Over-100 values must be clamped to 100.0, negatives to 0.0
        exp_over = ViralExplanation.from_dict({
            "acousticEnergyPercent": 150.0,
            "visualMotionPercent": -25.0,
            "speechTriggers": ["clutch"],
            "explanationSummary": "Over/under bounds"
        })
        self.assertEqual(exp_over.acoustic_energy_percent, 100.0)
        self.assertEqual(exp_over.visual_motion_percent, 0.0)

        # Exact boundary values
        exp_exact = ViralExplanation.from_dict({
            "acousticEnergyPercent": 0.0,
            "visualMotionPercent": 100.0,
            "speechTriggers": [],
            "explanationSummary": "Exact boundaries"
        })
        self.assertEqual(exp_exact.acoustic_energy_percent, 0.0)
        self.assertEqual(exp_exact.visual_motion_percent, 100.0)

    def test_adv_nil_and_malformed_speech_triggers(self):
        """Nil/null triggers, non-list, or array containing numbers/booleans."""
        # Null triggers
        exp_null = ViralExplanation.from_dict({
            "acousticEnergyPercent": 50.0,
            "visualMotionPercent": 50.0,
            "speechTriggers": None,
            "explanationSummary": "Null triggers"
        })
        self.assertIsInstance(exp_null.speech_triggers, list)
        self.assertEqual(len(exp_null.speech_triggers), 0)

        # Non-string triggers converted cleanly
        exp_mixed = ViralExplanation.from_dict({
            "acousticEnergyPercent": 50.0,
            "visualMotionPercent": 50.0,
            "speechTriggers": [123, True, "clutch", 45.6],
            "explanationSummary": "Mixed triggers"
        })
        self.assertEqual(exp_mixed.speech_triggers, ["123", "True", "clutch", "45.6"])

    def test_adv_clipdata_duration_recalculation(self):
        """DurationSec recalculation when durationSec is missing or non-positive."""
        payload = {
            "clipId": "clip_dur_calc",
            "startSec": 15.25,
            "endSec": 45.75,
            "durationSec": 0.0,
            "viralScore": 88.0,
            "explanation": {
                "acousticEnergyPercent": 70.0,
                "visualMotionPercent": 60.0,
                "speechTriggers": [],
                "explanationSummary": "Duration test"
            }
        }
        clip = ClipData.from_dict(payload)
        self.assertAlmostEqual(clip.duration_sec, 30.5, places=2)

    def test_adv_audio_offset_extreme_boundaries(self):
        """Audio offset unmarshaling with boundary and extreme floats (millisecond precision)."""
        offsets = [-2.0, 0.0, 6.0, -0.005, 0.005, 0.354123]
        for off in offsets:
            clip = ClipData(
                clip_id="c_off",
                start_sec=10.0,
                end_sec=30.0,
                viral_score=90.0,
                explanation=ViralExplanation(80.0, 70.0, [], "Summary"),
                audio_offset_sec=off
            )
            d = clip.to_dict()
            expected_rounded = round(off, 3)
            self.assertEqual(d["audioOffsetSec"], expected_rounded)
            deserialized = ClipData.from_dict(d)
            self.assertEqual(deserialized.audio_offset_sec, expected_rounded)

    def test_adv_empty_and_corrupt_json_validation(self):
        """Validation rejection on malformed and non-dictionary payloads."""
        valid, err = validate_clip_data_contract("invalid string")
        self.assertFalse(valid)
        self.assertIn("must be a JSON object", err)

        valid, err = validate_clip_data_contract({})
        self.assertFalse(valid)
        self.assertIn("Missing required key", err)

        # Missing explanation object
        valid, err = validate_clip_data_contract({"clipId": "c1"})
        self.assertFalse(valid)
        self.assertIn("Missing required object 'explanation'", err)

        # Incomplete explanation missing fields
        valid, err = validate_clip_data_contract({
            "clipId": "c1",
            "explanation": {"acousticEnergyPercent": 80.0}
        })
        self.assertFalse(valid)
        self.assertIn("missing one or more of the 4 required metric fields", err)

if __name__ == "__main__":
    unittest.main()
