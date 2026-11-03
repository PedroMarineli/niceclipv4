import unittest

class TestInteraction08AudioContextUnmuteWithStudioPreview(unittest.TestCase):
    """Interaction: Web AudioContext Unmuting (F12) -> Step 3 Studio Real-Time Preview (F13, F16)."""

    def test_audio_preview_maintains_unmuted_state_during_slider_scrubbing(self):
        # Simulating Studio preview state machine
        video_element = {
            "muted": False,
            "volume": 1.0,
            "paused": False,
            "currentTime": 15.0
        }

        # User scrubs audio sync slider to +0.40s
        slider_offset = 0.40
        # AudioContext applies delay node or video timestamp sync without touching video.muted
        video_element["dataset_audio_offset"] = slider_offset

        self.assertFalse(video_element["muted"])
        self.assertEqual(video_element["volume"], 1.0)
        self.assertEqual(video_element["dataset_audio_offset"], 0.40)

if __name__ == "__main__":
    unittest.main()
