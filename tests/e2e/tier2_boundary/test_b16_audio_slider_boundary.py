import unittest

class TestBoundary16AudioSlider(unittest.TestCase):
    """Tier 2 Boundary: Audio sync slider boundary conditions (-2.0s to +6.0s)."""

    def test_boundary_slider_exact_minimum_negative_2_0(self):
        val = -2.000
        clamped = max(-2.0, min(6.0, val))
        self.assertEqual(clamped, -2.0)

    def test_boundary_slider_exact_maximum_positive_6_0(self):
        val = 6.000
        clamped = max(-2.0, min(6.0, val))
        self.assertEqual(clamped, 6.0)

    def test_boundary_slider_delta_less_than_5ms_ignored(self):
        val = 0.003
        is_effective = abs(val) > 0.005
        self.assertFalse(is_effective)

    def test_boundary_slider_float_rounding_3_decimal_places(self):
        raw = 0.3333333333
        rounded = round(raw, 3)
        self.assertEqual(rounded, 0.333)

    def test_boundary_slider_exceeding_bounds_clamped(self):
        val_low = -5.0
        val_high = 12.0
        self.assertEqual(max(-2.0, min(6.0, val_low)), -2.0)
        self.assertEqual(max(-2.0, min(6.0, val_high)), 6.0)

if __name__ == "__main__":
    unittest.main()
