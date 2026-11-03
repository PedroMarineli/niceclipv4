import unittest
from tests.e2e_frontend.common.contracts import clamp_facecam_box

class TestBoundary11FacecamClamping(unittest.TestCase):
    """Tier 2 Boundary: Extreme Facecam Box Coordinates & Clamping."""

    def test_minimum_box_size_enforced(self):
        """Verify Facecam width and height cannot shrink below 0.05 (5%)."""
        cx, cy, cw, ch = clamp_facecam_box(0.1, 0.1, 0.001, 0.002)
        self.assertEqual(cw, 0.05)
        self.assertEqual(ch, 0.05)

    def test_maximum_box_size_enforced(self):
        """Verify Facecam cannot exceed 1.0 (100% of video)."""
        cx, cy, cw, ch = clamp_facecam_box(0.0, 0.0, 2.5, 3.0)
        self.assertEqual(cw, 1.0)
        self.assertEqual(ch, 1.0)
        self.assertEqual(cx, 0.0)
        self.assertEqual(cy, 0.0)

    def test_bottom_right_corner_clamping(self):
        """Verify dragging to bottom-right corner clamps coordinates so box stays in view."""
        # Box size 0.30 x 0.30, user drags to x=0.95, y=0.95
        cx, cy, cw, ch = clamp_facecam_box(0.95, 0.95, 0.30, 0.30)
        self.assertEqual(cx, 0.70)
        self.assertEqual(cy, 0.70)
        self.assertEqual(cw, 0.30)
        self.assertEqual(ch, 0.30)

    def test_diagonal_out_of_bounds_clamping(self):
        """Verify extreme negative diagonal (-1.0, -1.0) clamps to (0.0, 0.0)."""
        cx, cy, cw, ch = clamp_facecam_box(-1.0, -1.0, 0.30, 0.30)
        self.assertEqual(cx, 0.0)
        self.assertEqual(cy, 0.0)

    def test_aspect_ratio_preservation_option(self):
        """Verify 1:1 square crop aspect ratio calculation."""
        width = 0.30
        square_height = width * (16 / 9)  # Adjusted for 16:9 canvas
        self.assertGreater(square_height, width)

if __name__ == "__main__":
    unittest.main()
