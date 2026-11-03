"""
Tier 5 Adversarial Test Suite - AI Worker Hardware & Sanitization.
Stress tests Faster-Whisper model size sanitization, CPU int8 / CUDA detection, and safe prompt extraction.
"""

import unittest
import sys
from pathlib import Path
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
PY_AI_DIR = REPO_ROOT / "py-niceclip-ai"
if str(PY_AI_DIR) not in sys.path:
    sys.path.insert(0, str(PY_AI_DIR))

try:
    import transcriber
    AudioTranscriber = transcriber.AudioTranscriber
except Exception:
    AudioTranscriber = None

class TestAdv04AIHardwareSanitization(unittest.TestCase):
    """Stress testing AI worker model sanitization and compute device selection."""

    def test_adv_whisper_model_name_adversarial_sanitization(self):
        """Sanitizing malformed, uppercase, spaced, or invalid model names."""
        evaluator = AIWorkerConfigEvaluator()
        
        # Valid models with casing and whitespace
        m, valid = evaluator.resolve_model_size("  TINY  ")
        self.assertEqual(m, "tiny")
        self.assertTrue(valid)

        m, valid = evaluator.resolve_model_size("Medium")
        self.assertEqual(m, "medium")
        self.assertTrue(valid)

        # Completely invalid or malicious model names fall back to base
        invalid_names = ["gpt-4", "whisper_custom_v99", "", "null", "../../../etc/passwd"]
        for bad in invalid_names:
            m, valid = evaluator.resolve_model_size(bad, default_model="base")
            self.assertEqual(m, "base")
            self.assertFalse(valid)

    def test_adv_compute_device_resolution_matrix(self):
        """Matrix testing of CUDA device counts and user preferences."""
        evaluator = AIWorkerConfigEvaluator()

        # 0 GPUs found -> Must force CPU int8
        res = evaluator.resolve_compute_device(cuda_device_count=0, device_preference="auto")
        self.assertEqual(res["device"], "cpu")
        self.assertEqual(res["compute_type"], "int8")

        # Explicit CPU preference overrides available GPUs
        res = evaluator.resolve_compute_device(cuda_device_count=2, device_preference="cpu")
        self.assertEqual(res["device"], "cpu")
        self.assertEqual(res["compute_type"], "int8")

        # GPU available with auto or cuda preference -> CUDA float16
        res = evaluator.resolve_compute_device(cuda_device_count=1, device_preference="auto")
        self.assertEqual(res["device"], "cuda")
        self.assertEqual(res["compute_type"], "float16")

    def test_adv_safe_prompt_construction_against_injection(self):
        """Verify prompt construction cleans URLs, stream bot commands, and special characters."""
        if AudioTranscriber is None:
            self.skipTest("transcriber module could not be imported")

        title = "LIVE ON! !drop !sensi // https://discord.gg/scam VALORANT CLUTCH 2026-11-01"
        prompt = AudioTranscriber._build_safe_prompt(title, user_prompt="Foco no clutch")
        
        # Prohibited elements must be absent
        self.assertNotIn("!drop", prompt)
        self.assertNotIn("!sensi", prompt)
        self.assertNotIn("https://", prompt)
        self.assertNotIn("//", prompt)
        self.assertNotIn("2026-11-01", prompt)
        
        # Factual keywords preserved
        self.assertIn("VALORANT", prompt)
        self.assertIn("CLUTCH", prompt)
        self.assertIn("Foco no clutch", prompt)

    def test_adv_device_resolution_in_transcriber_class(self):
        """Direct test of AudioTranscriber._resolve_device_and_compute."""
        if AudioTranscriber is None:
            self.skipTest("transcriber module could not be imported")

        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            tx = AudioTranscriber(data_dir=tmp, device="auto")
            dev, comp = tx._resolve_device_and_compute("cpu")
            self.assertEqual(dev, "cpu")
            self.assertEqual(comp, "int8")

            dev, comp = tx._resolve_device_and_compute("cuda")
            self.assertEqual(dev, "cuda")
            self.assertEqual(comp, "float16")

if __name__ == "__main__":
    unittest.main()
