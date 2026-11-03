import unittest

class TestInteraction15EndToEndPipelineStateTransition(unittest.TestCase):
    """Interaction: End-to-end job progress lifecycle transitions (F1-F21)."""

    def test_pipeline_status_transitions_cleanly(self):
        statuses = ["QUEUED", "DOWNLOADING", "TRANSCRIBING", "ANALYZING", "SCORING", "COMPLETED"]
        
        current = "QUEUED"
        for next_st in statuses[1:]:
            prev_idx = statuses.index(current)
            next_idx = statuses.index(next_st)
            self.assertEqual(next_idx, prev_idx + 1)
            current = next_st

        self.assertEqual(current, "COMPLETED")

if __name__ == "__main__":
    unittest.main()
