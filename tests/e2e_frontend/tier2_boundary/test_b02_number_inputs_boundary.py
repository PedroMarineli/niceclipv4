import unittest
from tests.e2e_frontend.common.contracts import validate_number_input_step, apply_nudge

class TestBoundary02NumberInputs(unittest.TestCase):
    """Tier 2 Boundary: Studio Numeric Input Values & Extreme Numbers."""

    def test_zero_timestamp_validation(self):
        """Verify 0.00 is valid with step='any' and step='0.01'."""
        self.assertTrue(validate_number_input_step("0", "any"))
        self.assertTrue(validate_number_input_step("0.00", "0.01"))

    def test_nudge_clamping_at_zero(self):
        """Verify nudge negative operation never produces negative timestamps."""
        res = apply_nudge(0.25, -0.50, min_val=0.0)
        self.assertEqual(res, 0.0)
        self.assertGreaterEqual(res, 0.0)

    def test_extreme_large_timestamp_duration(self):
        """Verify handling of multi-hour timestamps (e.g. 10-hour stream: 36000.00s)."""
        large_time = 36000.75
        self.assertTrue(validate_number_input_step(str(large_time), "any"))
        nudged = apply_nudge(large_time, 0.50)
        self.assertEqual(nudged, 36001.25)

    def test_floating_point_precision_rounding(self):
        """Verify that floating point arithmetic (e.g. 0.1 + 0.2 = 0.30000000000000004) is rounded to 2 decimals."""
        nudged = apply_nudge(0.10, 0.20)
        self.assertEqual(nudged, 0.30)
        self.assertEqual(str(nudged), "0.3")

    def test_invalid_non_numeric_strings_handled(self):
        """Verify non-numeric string input fails step validation cleanly without exception."""
        self.assertFalse(validate_number_input_step("abc", "0.01"))
        self.assertFalse(validate_number_input_step("--", "0.01"))

if __name__ == "__main__":
    unittest.main()
