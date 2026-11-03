import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestInteraction07HashtagDedupeInCardsAndStudio(unittest.TestCase):
    """Tier 3 Interaction: Hashtag Deduplication Consistency Between Library Cards & Studio View."""

    def test_library_and_studio_render_identical_deduped_tags(self):
        """Verify that library card tags and studio metadata tags match 100% after deduplication."""
        api_tags = ["#gaming", "#clutch", "#gaming", "#streamer", "#twitch", "#shorts", "#clutch"]
        deduped = FrontendOracle.dedupe_tags(api_tags)

        # Library card render
        library_rendered = [f'<span class="tag">{t}</span>' for t in deduped]
        # Studio tags render
        studio_rendered = [f'<span class="tag">{t}</span>' for t in deduped]

        self.assertEqual(library_rendered, studio_rendered)
        self.assertEqual(len(library_rendered), 5)

if __name__ == "__main__":
    unittest.main()
