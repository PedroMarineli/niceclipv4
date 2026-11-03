import unittest
from tests.e2e.common.contracts import CaptionWord
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestBoundary19ASSSync(unittest.TestCase):
    """Tier 2 Boundary: ASS subtitle synchronization boundary conditions."""

    def test_boundary_words_duration_exactly_40ms_pruned(self):
        words = [CaptionWord("micro", 1.000, 1.040)]  # duration 0.040s -> pruned!
        synced = RenderEngineSimulator.synchronize_caption_words(words, 0.0)
        self.assertEqual(len(synced), 0)

    def test_boundary_words_duration_41ms_kept(self):
        words = [CaptionWord("ok", 1.000, 1.041)]  # duration 0.041s -> kept!
        synced = RenderEngineSimulator.synchronize_caption_words(words, 0.0)
        self.assertEqual(len(synced), 1)

    def test_boundary_negative_offset_exceeding_word_start(self):
        words = [CaptionWord("inicio", 0.100, 0.600)]
        synced = RenderEngineSimulator.synchronize_caption_words(words, audio_offset_sec=-1.000)
        self.assertEqual(synced[0].start, 0.0)
        self.assertGreater(synced[0].end, 0.0)

    def test_boundary_empty_word_list(self):
        synced = RenderEngineSimulator.synchronize_caption_words([], audio_offset_sec=0.500)
        self.assertEqual(len(synced), 0)

    def test_boundary_cold_open_offset_zero(self):
        words = [CaptionWord("normal", 2.000, 2.500)]
        synced = RenderEngineSimulator.synchronize_caption_words(words, audio_offset_sec=0.0, cold_open_offset_sec=0.0)
        self.assertEqual(synced[0].start, 2.000)

if __name__ == "__main__":
    unittest.main()
