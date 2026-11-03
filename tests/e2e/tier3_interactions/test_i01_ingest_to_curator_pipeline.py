import unittest
from tests.e2e.common.ingest_harness import IngestionValidator
from tests.e2e.common.curator_harness import derive_viral_explanation
from tests.e2e.common.contracts import ClipData

class TestInteraction01IngestToCuratorPipeline(unittest.TestCase):
    """Interaction: Codec Normalization (F6) -> Acoustic/Motion Extraction -> Curator Explainability (F3)."""

    def test_ingest_normalized_audio_feeds_curator_explanation(self):
        # 1. Normalization parameters
        cmd = ["ffmpeg", "-i", "raw.mp4", "-c:v", "libx264", "-c:a", "aac", "-movflags", "+faststart", "normalized.mp4"]
        valid_cmd, _ = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(valid_cmd)

        # 2. Feeding normalized audio & motion stream into curator derivation
        exp = derive_viral_explanation(
            rms_peak=0.82,
            max_stream_rms=0.95,
            motion_score=0.68,
            raw_transcript="olha o capa isolado boa",
            climax_sec=75.0
        )
        self.assertAlmostEqual(exp.acoustic_energy_percent, 86.3, delta=0.5)
        self.assertAlmostEqual(exp.visual_motion_percent, 68.0, delta=0.5)
        self.assertIn("capa", exp.speech_triggers)
        self.assertIn("isolado", exp.speech_triggers)

        # 3. Encapsulate into ClipData
        clip = ClipData("clip_pipe_01", 60.0, 90.0, 84.5, exp)
        self.assertEqual(clip.duration_sec, 30.0)
        self.assertIn("Pico acústico", clip.explanation.explanation_summary)

if __name__ == "__main__":
    unittest.main()
