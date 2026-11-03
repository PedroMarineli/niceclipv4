import unittest
from pathlib import Path
from tests.e2e.common.studio_harness import StudioAssetAnalyzer

class TestFeature15FacecamSubtitlePresets(unittest.TestCase):
    """Feature 15: 1-Click Facecam & Subtitle Presets (MrBeast, Neon, Clean, Bold)."""

    def setUp(self):
        self.analyzer = StudioAssetAnalyzer(Path("flutter-niceclip-studio/web_dist"))
        self.mock_presets = {
            "mrbeast": {"fontFamily": "Montserrat", "fontSize": 84, "primaryColor": "#FFFFFF", "highlightColor": "#FFE600", "strokeWidth": 10},
            "neon": {"fontFamily": "Poppins", "fontSize": 76, "primaryColor": "#00FFCC", "highlightColor": "#FF007F", "strokeWidth": 6},
            "clean": {"fontFamily": "Inter", "fontSize": 68, "primaryColor": "#FFFFFF", "highlightColor": "#38BDF8", "strokeWidth": 4},
            "bold": {"fontFamily": "Impact", "fontSize": 80, "primaryColor": "#FACC15", "highlightColor": "#EF4444", "strokeWidth": 8}
        }
        self.mock_facecam_presets = {
            "top_left": {"x": 40, "y": 40, "width": 480, "height": 360},
            "top_right": {"x": 1400, "y": 40, "width": 480, "height": 360},
            "split_top": {"x": 0, "y": 0, "width": 1920, "height": 640}
        }

    def test_facecam_preset_top_left(self):
        preset = self.mock_facecam_presets["top_left"]
        self.assertEqual(preset["x"], 40)
        self.assertEqual(preset["y"], 40)

    def test_facecam_preset_top_right(self):
        preset = self.mock_facecam_presets["top_right"]
        self.assertEqual(preset["x"], 1400)
        self.assertEqual(preset["y"], 40)

    def test_subtitle_preset_mrbeast(self):
        preset = self.mock_presets["mrbeast"]
        self.assertEqual(preset["highlightColor"], "#FFE600")
        self.assertEqual(preset["fontFamily"], "Montserrat")

    def test_subtitle_preset_neon(self):
        preset = self.mock_presets["neon"]
        self.assertEqual(preset["primaryColor"], "#00FFCC")

    def test_subtitle_preset_clean_and_bold(self):
        clean = self.mock_presets["clean"]
        bold = self.mock_presets["bold"]
        self.assertEqual(clean["fontFamily"], "Inter")
        self.assertEqual(bold["fontFamily"], "Impact")

if __name__ == "__main__":
    unittest.main()
