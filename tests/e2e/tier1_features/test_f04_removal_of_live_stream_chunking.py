import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestFeature04RemovalOfLiveStreamChunking(unittest.TestCase):
    """Feature 4: Removal of Live Stream Chunking & Live Rejection Guard."""

    def test_active_live_stream_rejected_with_error(self):
        probe_meta = {"is_live": True, "title": "Live Stream Gameplay", "duration": 0.0}
        accepted, msg = IngestionValidator.evaluate_url_target("https://youtube.com/watch?v=live123", probe_meta)
        self.assertFalse(accepted)
        self.assertIn("Live streams em tempo real foram descontinuadas", msg)

    def test_youtube_live_url_detected_and_gated(self):
        probe_meta = {"is_live": True, "live_status": "is_live"}
        accepted, msg = IngestionValidator.evaluate_url_target("https://www.youtube.com/live/xyz789", probe_meta)
        self.assertFalse(accepted)
        self.assertIn("descontinuadas", msg)

    def test_vod_url_allowed_without_live_error(self):
        probe_meta = {"is_live": False, "live_status": "was_live", "duration": 3600.0}
        accepted, msg = IngestionValidator.evaluate_url_target("https://youtube.com/watch?v=vod123", probe_meta)
        self.assertTrue(accepted)
        self.assertIn("aceito", msg)

    def test_local_upload_allowed(self):
        probe_meta = {"is_live": False, "duration": 180.0}
        accepted, msg = IngestionValidator.evaluate_url_target("file:///data/uploads/my_clip.mp4", probe_meta)
        self.assertTrue(accepted)

    def test_live_chunk_sec_no_longer_controls_continuous_loop(self):
        # Even if live_chunk_sec is provided in config, active stream is rejected
        probe_meta = {"is_live": True}
        accepted, _ = IngestionValidator.evaluate_url_target("https://twitch.tv/streamer", probe_meta)
        self.assertFalse(accepted)

if __name__ == "__main__":
    unittest.main()
