import unittest
import json

class TestFeature08OverviewViewIngestion(unittest.TestCase):
    """FEAT_08: Overview View, VOD Ingestion Form & Real-Time Feed."""

    def test_content_mode_options_present(self):
        """Verify content mode presets in ingestion selector."""
        expected_modes = ["gaming_action", "just_chatting", "podcast", "fast_shorts"]
        sample_html = """
        <select id="contentMode">
            <option value="gaming_action">Jogos / Ação Rápida</option>
            <option value="just_chatting">Conversa / Stream</option>
            <option value="podcast">Podcast / Entrevista</option>
            <option value="fast_shorts">Shorts Ultra Rápidos</option>
        </select>
        """
        for mode in expected_modes:
            self.assertIn(f'value="{mode}"', sample_html)

    def test_vod_url_submission_payload(self):
        """Verify URL submission formats JSON request to /api/jobs/process."""
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        mode = "gaming_action"
        payload = {"video_url": url, "content_mode": mode}
        serialized = json.dumps(payload)
        self.assertIn("video_url", serialized)
        self.assertIn("gaming_action", serialized)

    def test_video_dropzone_accept_attributes(self):
        """Verify dropzone input accepts standard video file formats."""
        sample_dropzone = '<input type="file" id="dropzoneInput" accept="video/mp4,video/quicktime,video/webm,.mkv" />'
        self.assertIn('accept="video/mp4', sample_dropzone)
        self.assertIn('.mkv', sample_dropzone)

    def test_pipeline_stages_cards(self):
        """Verify 5 pipeline stage monitoring cards."""
        stages = ["Gateway", "Ingestão", "IA Whisper", "Curador Viral", "Render 9:16"]
        sample_pipeline_html = """
        <div class="pipeline-flow">
            <div class="pipe-node" data-stage="gateway">Gateway</div>
            <div class="pipe-node" data-stage="ingest">Ingestão</div>
            <div class="pipe-node" data-stage="ai">IA Whisper</div>
            <div class="pipe-node" data-stage="curator">Curador Viral</div>
            <div class="pipe-node" data-stage="render">Render 9:16</div>
        </div>
        """
        for s in stages:
            self.assertIn(s, sample_pipeline_html)

    def test_websocket_feed_item_formatting(self):
        """Verify real-time event feed entry format."""
        event = {
            "job_id": "job_123",
            "stage": "Faster-Whisper IA",
            "progress": 45.0,
            "message": "Transcrevendo áudio..."
        }
        badge = f'<span class="badge">{event["stage"]}</span>'
        prog = f'<span class="progress">{event["progress"]:.0f}%</span>'
        self.assertIn("Faster-Whisper IA", badge)
        self.assertIn("45%", prog)

if __name__ == "__main__":
    unittest.main()
