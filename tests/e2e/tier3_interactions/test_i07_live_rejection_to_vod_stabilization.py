import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestInteraction07LiveRejectionToVODStabilization(unittest.TestCase):
    """Interaction: Ingest Live Rejection (F4) -> Clean VOD Download with Node.js decipher (F5, F7)."""

    def test_live_stream_rejected_while_vod_succeeds_with_bestaudio(self):
        # 1. Attempting active live stream
        live_probe = {"is_live": True, "title": "Championship Finals LIVE"}
        ok, reason = IngestionValidator.evaluate_url_target("https://youtube.com/live/finals", live_probe)
        self.assertFalse(ok)
        self.assertIn("descontinuadas", reason)

        # 2. Sending finished VOD of the same event
        vod_probe = {"is_live": False, "live_status": "was_live", "duration": 7200.0}
        ok_vod, msg_vod = IngestionValidator.evaluate_url_target("https://youtube.com/watch?v=finals_vod", vod_probe)
        self.assertTrue(ok_vod)

        # 3. yt-dlp arguments formatted with bestvideo+bestaudio
        ytdlp_args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=finals_vod")
        self.assertIn("-f", ytdlp_args)
        self.assertIn("bestvideo+bestaudio/best", ytdlp_args)

if __name__ == "__main__":
    unittest.main()
