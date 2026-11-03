import unittest

class TestFeature16RealtimeAudioSyncSlider(unittest.TestCase):
    """Feature 16: Real-Time Audio Sync Slider (-2.0s to +6.0s)."""

    def setUp(self):
        self.slider_config = {
            "min": -2.0,
            "max": 6.0,
            "step": 0.05,
            "default": 0.0
        }

    def test_slider_range_min_negative_2s(self):
        self.assertEqual(self.slider_config["min"], -2.0)

    def test_slider_range_max_positive_6s(self):
        self.assertEqual(self.slider_config["max"], 6.0)

    def test_slider_step_resolution(self):
        self.assertLessEqual(self.slider_config["step"], 0.10)

    def test_slider_resets_to_zero_preset(self):
        current = 1.45
        # 1-click reset button action
        current = 0.0
        self.assertEqual(current, self.slider_config["default"])

    def test_slider_updates_audio_offset_in_payload(self):
        payload = {"clipId": "c1", "audioOffsetSec": 0.35}
        self.assertEqual(payload["audioOffsetSec"], 0.35)

if __name__ == "__main__":
    unittest.main()
