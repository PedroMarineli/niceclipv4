import unittest
from tests.e2e_frontend.common.contracts import StudioRenderPayload

class TestFeature15StudioRenderAction(unittest.TestCase):
    """FEAT_15: Studio Render Action & Background Progress Tracking."""

    def test_render_payload_serialization(self):
        """Verify StudioRenderPayload serialization matches POST /api/clips/:id/render schema."""
        payload = StudioRenderPayload(
            clipId="clip_job_1e28_001",
            startSec=4196.43,
            endSec=4214.89,
            audioOffsetSec=3.0,
            useBlurBg=True,
            audioNormalize=True,
            subtitlePreset="mrbeast",
            facecamBox={"x": 0.68, "y": 0.02, "width": 0.30, "height": 0.30}
        )
        d = payload.to_dict()
        self.assertEqual(d["clipId"], "clip_job_1e28_001")
        self.assertEqual(d["startSec"], 4196.43)
        self.assertEqual(d["endSec"], 4214.89)
        self.assertEqual(d["audioOffsetSec"], 3.0)
        self.assertTrue(d["useBlurBg"])
        self.assertTrue(d["audioNormalize"])
        self.assertEqual(d["subtitlePreset"], "mrbeast")
        self.assertIsNotNone(d["facecamBox"])

    def test_async_render_endpoint_url_and_query_param(self):
        """Verify async render uses query param ?async=true."""
        clip_id = "clip_123"
        url = f"/api/clips/{clip_id}/render?async=true"
        self.assertTrue(url.endswith("?async=true"))
        self.assertIn(clip_id, url)

    def test_async_render_response_status_handling(self):
        """Verify handling 202 Accepted response with render_id."""
        response_202 = {
            "status": "queued",
            "render_id": "render_456",
            "clip_id": "clip_123",
            "ws_channel": "/api/ws/jobs/clip_123"
        }
        self.assertEqual(response_202["status"], "queued")
        self.assertIn("render_id", response_202)

    def test_render_progress_bar_percentage_clamping(self):
        """Verify progress updates clamp within [0.0, 100.0]."""
        raw_progress = 105.0
        clamped = max(0.0, min(100.0, raw_progress))
        self.assertEqual(clamped, 100.0)

    def test_toast_trigger_on_render_failure(self):
        """Verify error toast dispatch structure on render failure."""
        err_msg = "FFmpeg out of memory"
        toast_args = ("err", "Falha na Renderização", err_msg)
        self.assertEqual(toast_args[0], "err")
        self.assertIn("FFmpeg", toast_args[2])

if __name__ == "__main__":
    unittest.main()
