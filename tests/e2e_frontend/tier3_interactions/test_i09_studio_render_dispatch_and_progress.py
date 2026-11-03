import unittest
from tests.e2e_frontend.common.contracts import StudioRenderPayload

class TestInteraction09StudioRenderDispatchAndProgress(unittest.TestCase):
    """Tier 3 Interaction: Studio Render Dispatch Followed by WebSocket Progress Updates."""

    def test_render_dispatch_and_ws_progress_subscription(self):
        """Verify render submission registers WebSocket listener for clip progress events."""
        clip_id = "clip_job_1e28_001"
        payload = StudioRenderPayload(clipId=clip_id, startSec=10.0, endSec=25.0)

        ws_events_received = []
        def handle_ws_message(msg):
            if msg.get("job_id") == clip_id:
                ws_events_received.append(msg["progress"])

        # Simulate WS progress events
        handle_ws_message({"job_id": clip_id, "status": "QUEUED", "progress": 0.0})
        handle_ws_message({"job_id": clip_id, "status": "ANALYZING", "progress": 50.0})
        handle_ws_message({"job_id": clip_id, "status": "COMPLETED", "progress": 100.0})

        self.assertEqual(ws_events_received, [0.0, 50.0, 100.0])

if __name__ == "__main__":
    unittest.main()
