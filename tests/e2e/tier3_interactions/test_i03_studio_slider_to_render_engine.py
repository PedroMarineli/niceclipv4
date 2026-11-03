import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator
from tests.e2e.common.contracts import CaptionWord

class TestInteraction03StudioSliderToRenderEngine(unittest.TestCase):
    """Interaction: Web Studio Slider (F16) -> FFmpeg adelay/atrim (F18) -> ASS Subtitle Sync (F19)."""

    def test_positive_slider_offset_syncs_audio_and_ass_subtitles(self):
        offset_sec = 0.350  # +350ms delay set via slider
        
        # 1. FFmpeg audio filter
        filters = RenderEngineSimulator.build_audio_filter_chain(offset_sec, normalize=True)
        self.assertEqual(filters[0], "adelay=350:all=1")

        # 2. ASS Subtitle shift
        words = [
            CaptionWord("Primeira", 0.500, 0.900),
            CaptionWord("palavra", 0.950, 1.400)
        ]
        synced = RenderEngineSimulator.synchronize_caption_words(words, audio_offset_sec=offset_sec)
        
        # Check that subtitle words are delayed by exactly 350ms to match the audio
        self.assertAlmostEqual(synced[0].start, 0.850, places=3)
        self.assertAlmostEqual(synced[0].end, 1.250, places=3)
        self.assertAlmostEqual(synced[1].start, 1.300, places=3)
        self.assertAlmostEqual(synced[1].end, 1.750, places=3)

if __name__ == "__main__":
    unittest.main()
