import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestScenario04TwitchVODImportWithLiveGuard(unittest.TestCase):
    """
    Scenario 4: Twitch Creator with Live Guard Workflow.
    - Creator attempts to submit active live stream -> rejected with helpful guidance.
    - Creator submits completed Twitch VOD -> accepted for H.264/AAC normalization.
    """

    def test_twitch_live_rejection_and_subsequent_vod_ingestion(self):
        # 1. Active live stream submission
        live_url = "https://twitch.tv/streamer_live"
        live_probe = {"is_live": True, "title": "Streamer Playing CS2"}
        ok_live, err_live = IngestionValidator.evaluate_url_target(live_url, live_probe)
        self.assertFalse(ok_live)
        self.assertIn("Live streams em tempo real foram descontinuadas", err_live)

        # 2. Subsequent VOD link submission after live ends
        vod_url = "https://twitch.tv/videos/1234567890"
        vod_probe = {"is_live": False, "duration": 10800.0, "title": "Streamer Playing CS2 (VOD)"}
        ok_vod, msg_vod = IngestionValidator.evaluate_url_target(vod_url, vod_probe)
        self.assertTrue(ok_vod)

        # 3. Codec normalization command
        cmd = ["ffmpeg", "-i", "twitch_raw.mp4", "-c:v", "libx264", "-c:a", "aac", "-movflags", "+faststart", "ready.mp4"]
        valid_cmd, _ = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(valid_cmd)

if __name__ == "__main__":
    unittest.main()
