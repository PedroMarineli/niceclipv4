import unittest
from tests.e2e.common.ingest_harness import IngestionValidator
from tests.e2e.common.curator_harness import derive_viral_explanation, check_no_clickbait
from tests.e2e.common.contracts import ClipData, CaptionWord, validate_clip_data_contract
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestScenario01FullGamingVODClippingFlow(unittest.TestCase):
    """
    Scenario 1: Complete Gaming Creator Workflow (Valorant 2h VOD).
    Step 1: Import completed VOD link.
    Step 2: Detect clutch highlight with transparent acoustic (92%) & motion (84%) metrics.
    Step 3: Studio 9:16 editor with MrBeast subtitle styling and +0.35s audio sync.
    Step 4: Render engine executes adelay + ASS subtitle timing alignment to export MP4 1080x1920.
    """

    def test_complete_gaming_vod_clipping_flow(self):
        # Step 1: Ingestion
        vod_url = "https://youtube.com/watch?v=valorant_clutch_stream"
        probe = {"is_live": False, "live_status": "was_live", "duration": 7200.0}
        accepted, _ = IngestionValidator.evaluate_url_target(vod_url, probe)
        self.assertTrue(accepted)

        # Step 2: Curation & Explainability
        exp = derive_viral_explanation(
            rms_peak=0.92,
            max_stream_rms=1.00,
            motion_score=0.84,
            raw_transcript="olha o clutch do cara ganhou 1v4 gg amassei",
            climax_sec=184.0
        )
        self.assertEqual(exp.acoustic_energy_percent, 92.0)
        self.assertEqual(exp.visual_motion_percent, 84.0)
        self.assertIn("clutch", exp.speech_triggers)
        self.assertIn("1v4", exp.speech_triggers)

        clip = ClipData("clip_val_01", 170.0, 200.0, 94.0, exp, audio_offset_sec=0.35)
        valid, _ = validate_clip_data_contract(clip.to_dict())
        self.assertTrue(valid)

        # Step 3 & 4: Subtitles & Rendering
        words = [
            CaptionWord("olha", 0.10, 0.40),
            CaptionWord("o", 0.41, 0.43),  # 0.02s pruned
            CaptionWord("clutch", 0.50, 0.90)
        ]
        synced_words = RenderEngineSimulator.synchronize_caption_words(words, audio_offset_sec=clip.audio_offset_sec)
        self.assertEqual(len(synced_words), 2)  # short word pruned
        self.assertAlmostEqual(synced_words[0].start, 0.45, places=2)

        filters = RenderEngineSimulator.build_audio_filter_chain(clip.audio_offset_sec, normalize=True)
        self.assertEqual(filters[0], "adelay=350:all=1")

        encoder = RenderEngineSimulator.select_encoder("auto", nvenc_available=True)
        self.assertEqual(encoder, "h264_nvenc")

if __name__ == "__main__":
    unittest.main()
