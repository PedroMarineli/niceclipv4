import unittest
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

class TestFeature08DynamicWhisperModelSelection(unittest.TestCase):
    """Feature 8: Dynamic Whisper Model Selection (tiny, base, small, medium)."""

    def test_model_selection_tiny(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("tiny")
        self.assertTrue(valid)
        self.assertEqual(model, "tiny")

    def test_model_selection_base(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("base")
        self.assertTrue(valid)
        self.assertEqual(model, "base")

    def test_model_selection_small(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("small")
        self.assertTrue(valid)
        self.assertEqual(model, "small")

    def test_model_selection_medium(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("medium")
        self.assertTrue(valid)
        self.assertEqual(model, "medium")

    def test_model_selection_invalid_falls_back_to_default(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("large-v3", default_model="small")
        self.assertFalse(valid)
        self.assertEqual(model, "small")

if __name__ == "__main__":
    unittest.main()
