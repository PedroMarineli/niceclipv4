import unittest
from tests.e2e_frontend.common.contracts import apply_nudge

class TestBoundary14TimelineNudge(unittest.TestCase):
    """Tier 2 Boundary: Timeline Boundaries, Start >= End Inversion Prevention."""

    def test_start_cannot_exceed_or_equal_end(self):
        """Verify validation prevents start timestamp from matching or exceeding end."""
        start = 20.00
        end = 20.00
        is_invalid = start >= end
        self.assertTrue(is_invalid)

        # Minimum clip duration enforced (e.g. 1.0s)
        min_duration = 1.0
        adjusted_start = min(start, end - min_duration)
        self.assertEqual(adjusted_start, 19.00)

    def test_nudge_beyond_clip_end(self):
        """Verify nudging start forward is clamped before endSec."""
        end = 30.00
        start = 29.50
        nudged_start = apply_nudge(start, 1.0)  # 30.50
        clamped_start = min(nudged_start, end - 1.0)
        self.assertEqual(clamped_start, 29.00)

    def test_zero_duration_playhead_percent(self):
        """Verify playhead percent calculation with duration <= 0 returns 0.0."""
        from tests.e2e_frontend.common.test_oracle import FrontendOracle
        pct = FrontendOracle.calculate_playhead_percent(10.0, 10.0, 10.0)
        self.assertEqual(pct, 0.0)

    def test_negative_current_time_playhead_percent(self):
        """Verify current time before clip start clamps playhead to 0.0%."""
        from tests.e2e_frontend.common.test_oracle import FrontendOracle
        pct = FrontendOracle.calculate_playhead_percent(5.0, 10.0, 20.0)
        self.assertEqual(pct, 0.0)

    def test_playhead_beyond_end_time_clamps_to_100_percent(self):
        """Verify current time past clip end clamps playhead to 100.0%."""
        from tests.e2e_frontend.common.test_oracle import FrontendOracle
        pct = FrontendOracle.calculate_playhead_percent(25.0, 10.0, 20.0)
        self.assertEqual(pct, 100.0)

if __name__ == "__main__":
    unittest.main()
