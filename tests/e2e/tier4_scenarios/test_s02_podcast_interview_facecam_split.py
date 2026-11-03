import unittest
from tests.e2e.common.curator_harness import derive_viral_explanation
from tests.e2e.common.contracts import ClipData, FacecamBox
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestScenario02PodcastInterviewFacecamSplit(unittest.TestCase):
    """
    Scenario 2: Talk Show / Podcast Creator Workflow.
    - Focus: high speech triggers, conversation climax, negative audio offset (-0.15s),
      and facecam split layout.
    """

    def test_podcast_interview_workflow(self):
        # 1. Curator extracts debate/speech moment
        exp = derive_viral_explanation(
            rms_peak=0.65,
            max_stream_rms=0.85,
            motion_score=0.25,  # Low gameplay motion, high speech tension
            raw_transcript="eu confesso que a historia foi bizarra nunca contei a verdade",
            climax_sec=320.0
        )
        self.assertIn("bizarra", [t.lower() for t in exp.speech_triggers])

        # 2. Facecam Box detected for speaker
        facecam = FacecamBox(x=100.0, y=80.0, width=640.0, height=480.0)
        clip = ClipData(
            "clip_pod_01",
            305.0,
            345.0,
            81.0,
            exp,
            audio_offset_sec=-0.15,
            tracking={"has_facecam": True, "layout_type": "split_gameplay_facecam", "facecam": facecam.to_dict()}
        )

        # 3. Audio filter synthesis for negative offset
        filters = RenderEngineSimulator.build_audio_filter_chain(clip.audio_offset_sec, normalize=True)
        self.assertEqual(filters[0], "atrim=start=0.150,asetpts=PTS-STARTPTS,apad")

if __name__ == "__main__":
    unittest.main()
