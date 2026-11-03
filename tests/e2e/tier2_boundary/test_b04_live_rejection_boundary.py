import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestBoundary04LiveRejection(unittest.TestCase):
    """Tier 2 Boundary: Edge cases for live stream rejection."""

    def test_boundary_live_url_with_query_params(self):
        url = "https://youtube.com/live/abc1234?feature=share&t=10"
        probe = {"is_live": True}
        accepted, msg = IngestionValidator.evaluate_url_target(url, probe)
        self.assertFalse(accepted)

    def test_boundary_premiering_video_status(self):
        url = "https://youtube.com/watch?v=prem123"
        probe = {"is_live": True, "live_status": "is_live"}
        accepted, msg = IngestionValidator.evaluate_url_target(url, probe)
        self.assertFalse(accepted)

    def test_boundary_twitch_live_stream_link(self):
        url = "https://twitch.tv/gaules"
        probe = {"is_live": True}
        accepted, msg = IngestionValidator.evaluate_url_target(url, probe)
        self.assertFalse(accepted)

    def test_boundary_malformed_url_handling(self):
        url = "not_a_valid_url"
        probe = {"is_live": False}
        accepted, msg = IngestionValidator.evaluate_url_target(url, probe)
        self.assertTrue(accepted)

    def test_boundary_live_status_null_or_empty(self):
        url = "https://youtube.com/watch?v=test1"
        probe = {"is_live": False, "live_status": None}
        accepted, msg = IngestionValidator.evaluate_url_target(url, probe)
        self.assertTrue(accepted)

if __name__ == "__main__":
    unittest.main()
