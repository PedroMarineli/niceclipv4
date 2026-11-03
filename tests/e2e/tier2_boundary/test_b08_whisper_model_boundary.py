import unittest
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

class TestBoundary08WhisperModel(unittest.TestCase):
    """Tier 2 Boundary: Whisper model name boundaries and normalization."""

    def test_boundary_uppercase_model_name_normalized(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("BASE")
        self.assertTrue(valid)
        self.assertEqual(model, "base")

    def test_boundary_whitespace_padded_model_name(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("  small  ")
        self.assertTrue(valid)
        self.assertEqual(model, "small")

    def test_boundary_empty_string_model_name(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("", default_model="tiny")
        self.assertFalse(valid)
        self.assertEqual(model, "tiny")

    def test_boundary_unsupported_large_v2_rejection(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size("large-v2", default_model="base")
        self.assertFalse(valid)
        self.assertEqual(model, "base")

    def test_boundary_null_model_name(self):
        model, valid = AIWorkerConfigEvaluator.resolve_model_size(None, default_model="medium")
        self.assertFalse(valid)
        self.assertEqual(model, "medium")

if __name__ == "__main__":
    unittest.main()
