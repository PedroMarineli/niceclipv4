import unittest
from tests.e2e.common.contracts import CaptionWord
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestInteraction09AudioOffsetWithColdOpenTeaser(unittest.TestCase):
    """Interaction: Cold Open Teaser Effect + AudioOffsetSec (F18) -> ASS Subtitle Offset Combination (F19)."""

    def test_cold_open_and_audio_offset_combine_for_ass_generation(self):
        # 3.0s cold open teaser + 0.20s audio offset = 3.20s total shift
        cold_open_duration = 3.000
        audio_offset = 0.200
        
        words = [
            CaptionWord("Primeira", 0.100, 0.500),
            CaptionWord("fala", 0.550, 0.900)
        ]

        synced = RenderEngineSimulator.synchronize_caption_words(
            words,
            audio_offset_sec=audio_offset,
            cold_open_offset_sec=cold_open_duration
        )

        self.assertAlmostEqual(synced[0].start, 3.300, places=3)
        self.assertAlmostEqual(synced[0].end, 3.700, places=3)
        self.assertAlmostEqual(synced[1].start, 3.750, places=3)

if __name__ == "__main__":
    unittest.main()
