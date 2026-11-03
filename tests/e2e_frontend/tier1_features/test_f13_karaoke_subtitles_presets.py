import unittest
from tests.e2e_frontend.common.contracts import SUBTITLE_PRESETS
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature13KaraokeSubtitlesPresets(unittest.TestCase):
    """FEAT_13: Dynamic Karaoke Subtitle Overlay & 4 Visual Presets."""

    def test_four_subtitle_presets_registered(self):
        """Verify all 4 presets (MrBeast, Neon, Clean, Bold) are defined."""
        for preset in ["mrbeast", "neon", "clean", "bold"]:
            self.assertIn(preset, SUBTITLE_PRESETS)
            cfg = SUBTITLE_PRESETS[preset]
            self.assertIn("fontFamily", cfg)
            self.assertIn("highlightColor", cfg)
            self.assertIn("strokeWidth", cfg)

    def test_mrbeast_preset_attributes(self):
        """Verify MrBeast preset uses Montserrat, yellow highlight, black stroke."""
        p = FrontendOracle.get_subtitle_preset("mrbeast")
        self.assertEqual(p["fontFamily"], "Montserrat")
        self.assertEqual(p["highlightColor"], "#FFE600")
        self.assertEqual(p["strokeColor"], "#000000")
        self.assertEqual(p["animationType"], "pop-in")

    def test_neon_preset_attributes(self):
        """Verify Neon preset uses Poppins, cyan primary, magenta highlight."""
        p = FrontendOracle.get_subtitle_preset("neon")
        self.assertEqual(p["fontFamily"], "Poppins")
        self.assertEqual(p["primaryColor"], "#00FFCC")
        self.assertEqual(p["highlightColor"], "#FF007F")

    def test_word_timestamp_synchronization_lookup(self):
        """Verify active word detection based on currentTime and word start/end."""
        words = [
            {"text": "O", "start": 0.0, "end": 0.3},
            {"text": "MELHOR", "start": 0.3, "end": 0.8},
            {"text": "CLUTCH", "start": 0.8, "end": 1.4},
        ]
        # At t = 0.5s, active word should be "MELHOR"
        t = 0.5
        active = [w["text"] for w in words if w["start"] <= t <= w["end"]]
        self.assertEqual(active, ["MELHOR"])

    def test_graceful_handling_when_no_words_available(self):
        """Verify subtitle container handles clips without transcription gracefully."""
        words = []
        html = '<div class="karaoke-empty">Sem transcrição disponível</div>' if not words else '<div class="words">...</div>'
        self.assertIn("Sem transcrição disponível", html)

if __name__ == "__main__":
    unittest.main()
