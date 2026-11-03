import unittest
from tests.e2e.common.contracts import CaptionWord
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestFeature19ASSSubtitleAudioSync(unittest.TestCase):
    """Feature 19: ASS Subtitle Audio Sync (timeOffsetSec = coldOpenOffset + audioOffset)."""

    def setUp(self):
        self.words = [
            CaptionWord("Mano", 1.00, 1.30),
            CaptionWord("olha", 1.31, 1.33),  # duration 0.02s -> should be pruned!
            CaptionWord("isso", 1.40, 1.80)
        ]

    def test_subtitle_timing_shifted_by_positive_offset(self):
        synced = RenderEngineSimulator.synchronize_caption_words(
            self.words,
            audio_offset_sec=0.200,
            cold_open_offset_sec=0.0
        )
        # Word 1: 1.00 + 0.20 = 1.200
        self.assertEqual(synced[0].text, "Mano")
        self.assertAlmostEqual(synced[0].start, 1.200, places=3)
        self.assertAlmostEqual(synced[0].end, 1.500, places=3)

    def test_subtitle_timing_shifted_by_negative_offset(self):
        words = [CaptionWord("Teste", 2.00, 2.50)]
        synced = RenderEngineSimulator.synchronize_caption_words(
            words,
            audio_offset_sec=-0.300
        )
        self.assertAlmostEqual(synced[0].start, 1.700, places=3)
        self.assertAlmostEqual(synced[0].end, 2.200, places=3)

    def test_words_below_40ms_pruned(self):
        synced = RenderEngineSimulator.synchronize_caption_words(
            self.words,
            audio_offset_sec=0.0
        )
        texts = [w.text for w in synced]
        self.assertNotIn("olha", texts)
        self.assertIn("Mano", texts)
        self.assertIn("isso", texts)

    def test_start_times_clamped_to_zero(self):
        words = [CaptionWord("Comeco", 0.10, 0.40)]
        synced = RenderEngineSimulator.synchronize_caption_words(
            words,
            audio_offset_sec=-0.50  # would be -0.40
        )
        self.assertGreaterEqual(synced[0].start, 0.0)

    def test_cold_open_offset_combined_with_audio_offset(self):
        words = [CaptionWord("Cena", 1.00, 1.50)]
        synced = RenderEngineSimulator.synchronize_caption_words(
            words,
            audio_offset_sec=0.25,
            cold_open_offset_sec=2.00  # Total offset = 2.25
        )
        self.assertAlmostEqual(synced[0].start, 3.250, places=3)

if __name__ == "__main__":
    unittest.main()
