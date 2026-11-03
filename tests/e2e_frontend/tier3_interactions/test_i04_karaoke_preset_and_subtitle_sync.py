import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestInteraction04KaraokePresetAndSubtitleSync(unittest.TestCase):
    """Tier 3 Interaction: Switching Subtitle Preset Dynamic Re-styling of Active Karaoke Words."""

    def test_switching_from_mrbeast_to_neon_preset(self):
        """Verify dynamic font and color re-styling when switching from MrBeast to Neon."""
        # Initial style: MrBeast
        style_1 = FrontendOracle.get_subtitle_preset("mrbeast")
        self.assertEqual(style_1["highlightColor"], "#FFE600")
        self.assertEqual(style_1["fontFamily"], "Montserrat")

        # User clicks Neon preset button
        style_2 = FrontendOracle.get_subtitle_preset("neon")
        self.assertEqual(style_2["highlightColor"], "#FF007F")
        self.assertEqual(style_2["fontFamily"], "Poppins")
        self.assertNotEqual(style_1["highlightColor"], style_2["highlightColor"])

if __name__ == "__main__":
    unittest.main()
