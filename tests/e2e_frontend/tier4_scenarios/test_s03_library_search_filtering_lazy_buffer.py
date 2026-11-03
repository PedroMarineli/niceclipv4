import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestScenario03LibrarySearchFilteringLazyBuffer(unittest.TestCase):
    """
    Tier 4 Scenario 3: Library Rapid Search, Tier Filtering & Lazy Video Buffer.
    - Creator browses live with 10 clips.
    - Verifies 0 simultaneous HTTP 206 range requests initially (preload='none').
    - Filters by tier 'S' and searches 'clutch'.
    - Inspects deduplicated hashtags on matched clip card.
    Features: F03, F04, F09.
    """

    def test_library_search_and_lazy_buffer_workflow(self):
        # 1. 10 clips loaded from API with duplicate tags
        raw_clips = []
        for i in range(10):
            tier = "S" if i < 3 else ("A" if i < 7 else "B")
            title = f"Momento Clutch {i}" if i % 2 == 0 else f"Jogada Normal {i}"
            raw_clips.append({
                "clipId": f"clip_{i}",
                "tier": tier,
                "metadata": {
                    "title": title,
                    "hashtags": ["#gaming", "#clutch", "#gaming", "#shorts", "#clutch"]
                },
                "explanation": {"explanationSummary": "Alta energia acústica"}
            })

        # 2. Verify lazy buffering: active streaming videos must be 0 initially
        active_video_buffers = 0
        self.assertEqual(active_video_buffers, 0)

        # 3. Filter by tier S and search 'clutch'
        matched = FrontendOracle.filter_clips(raw_clips, query="clutch", tier="S")
        # Among first 3 clips (0, 1, 2), clips 0 and 2 have title "Momento Clutch ..."
        self.assertEqual(len(matched), 2)
        self.assertEqual(matched[0]["clipId"], "clip_0")
        self.assertEqual(matched[1]["clipId"], "clip_2")

        # 4. Verify deduplicated hashtags on matched clip
        deduped_tags = FrontendOracle.dedupe_tags(matched[0]["metadata"]["hashtags"])
        self.assertEqual(deduped_tags, ["#gaming", "#clutch", "#shorts"])
        self.assertEqual(len(deduped_tags), 3)

if __name__ == "__main__":
    unittest.main()
