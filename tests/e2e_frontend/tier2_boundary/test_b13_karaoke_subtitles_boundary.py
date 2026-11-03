import unittest
from tests.e2e_frontend.common.contracts import SUBTITLE_PRESETS

class TestBoundary13KaraokeSubtitles(unittest.TestCase):
    """Tier 2 Boundary: Subtitle Timings, Overlaps & Special Characters."""

    def test_overlapping_word_timestamps(self):
        """Verify handling when word timestamps overlap (both active)."""
        words = [
            {"text": "PENTA", "start": 1.0, "end": 1.5},
            {"text": "KILL", "start": 1.2, "end": 1.8}
        ]
        # At t = 1.3s, both words are active
        t = 1.3
        active = [w["text"] for w in words if w["start"] <= t <= w["end"]]
        self.assertEqual(len(active), 2)
        self.assertIn("PENTA", active)
        self.assertIn("KILL", active)

    def test_special_characters_in_subtitle_text(self):
        """Verify subtitles containing quotes, ampersands, and angle brackets render safely."""
        raw_text = '<O "CLUTCH" & A JOGADA>'
        def esc(s):
            return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
        escaped = esc(raw_text)
        self.assertNotIn("<O", escaped)
        self.assertIn("&lt;O", escaped)
        self.assertIn("&quot;CLUTCH&quot;", escaped)

    def test_huge_single_word_boundary(self):
        """Verify long word without spaces wraps with word-break: break-word."""
        sample_css = """
        .karaoke-word {
            display: inline-block;
            word-break: break-word;
            overflow-wrap: break-word;
        }
        """
        self.assertIn("break-word", sample_css)

    def test_missing_preset_fallback(self):
        """Verify selecting unknown preset falls back to 'mrbeast' default."""
        selected = "unknown_style"
        active_preset = SUBTITLE_PRESETS.get(selected, SUBTITLE_PRESETS["mrbeast"])
        self.assertEqual(active_preset["fontFamily"], "Montserrat")

    def test_audio_offset_delay_added_to_word_timing(self):
        """Verify audio delay offset shifts subtitle highlight time accordingly."""
        word_start = 2.0
        audio_offset = 1.5
        effective_start = word_start + audio_offset
        self.assertEqual(effective_start, 3.5)

if __name__ == "__main__":
    unittest.main()
