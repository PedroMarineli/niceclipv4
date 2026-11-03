import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestFeature05VODIngestionStabilization(unittest.TestCase):
    """Feature 5: VOD Ingestion Stabilization via yt-dlp."""

    def test_ytdlp_format_flag_bestvideo_bestaudio(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=vod123")
        self.assertIn("-f", args)
        f_idx = args.index("-f")
        self.assertEqual(args[f_idx + 1], "bestvideo+bestaudio/best")

    def test_ytdlp_merge_output_format_mp4(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=vod123")
        self.assertIn("--merge-output-format", args)
        fmt_idx = args.index("--merge-output-format")
        self.assertEqual(args[fmt_idx + 1], "mp4")

    def test_ytdlp_retry_and_timeout_parameters(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=vod123")
        self.assertIn("--socket-timeout", args)
        self.assertIn("--retries", args)

    def test_ytdlp_cookies_path_propagation(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=vod123", cookies_path="/tmp/cookies.txt")
        self.assertIn("--cookies", args)
        c_idx = args.index("--cookies")
        self.assertEqual(args[c_idx + 1], "/tmp/cookies.txt")

    def test_ytdlp_no_playlist_enforced(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/playlist?list=pl123")
        self.assertIn("--no-playlist", args)

if __name__ == "__main__":
    unittest.main()
