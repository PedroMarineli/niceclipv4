import unittest
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

class TestBoundary09CpuCuda(unittest.TestCase):
    """Tier 2 Boundary: CPU/CUDA auto-detection boundary edge cases."""

    def test_boundary_negative_device_count_clamped_to_zero(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=-1, device_preference="auto")
        self.assertEqual(res["device"], "cpu")
        self.assertEqual(res["compute_type"], "int8")

    def test_boundary_case_insensitive_device_preference(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=1, device_preference="CPU")
        self.assertEqual(res["device"], "cpu")

    def test_boundary_unknown_device_preference_falls_back_to_auto(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=1, device_preference="tpu")
        self.assertEqual(res["device"], "cuda")

    def test_boundary_multi_gpu_count(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=8, device_preference="auto")
        self.assertEqual(res["device"], "cuda")
        self.assertEqual(res["compute_type"], "float16")

    def test_boundary_int8_quantization_flag_fidelity(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=0)
        self.assertIn("int8", res["compute_type"])

if __name__ == "__main__":
    unittest.main()
