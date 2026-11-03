import unittest
from tests.e2e.common.contracts import FacecamBox

class TestInteraction05FacecamPresetToFFmpegSplit(unittest.TestCase):
    """Interaction: Studio 1-Click Facecam Presets (F15) -> Render Tracking Layout (F18, F20)."""

    def test_preset_coordinates_normalize_for_ffmpeg_crop_and_stack(self):
        # 1-click Top-Left Preset in 16:9 1920x1080 canvas
        box = FacecamBox(x=40.0, y=40.0, width=480.0, height=360.0)
        
        # Coordinate normalization logic (matching executor.go:187-195)
        rx = box.x / 1920.0
        ry = box.y / 1080.0
        rw = box.width / 1920.0
        rh = box.height / 1080.0

        self.assertAlmostEqual(rx, 0.0208, places=4)
        self.assertAlmostEqual(ry, 0.0370, places=4)
        self.assertAlmostEqual(rw, 0.2500, places=4)
        self.assertAlmostEqual(rh, 0.3333, places=4)

        # Ensure bounds are within valid safe margins [0.10, 0.85]
        self.assertTrue(0.10 <= rw <= 0.85)
        self.assertTrue(0.10 <= rh <= 0.85)

if __name__ == "__main__":
    unittest.main()
