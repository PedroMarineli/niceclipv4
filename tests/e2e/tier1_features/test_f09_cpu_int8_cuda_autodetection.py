import unittest
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

class TestFeature09CpuInt8CudaAutodetection(unittest.TestCase):
    """Feature 9: CPU int8 & CUDA Auto-Detection."""

    def test_cuda_auto_detection_when_gpus_available(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=1, device_preference="auto")
        self.assertEqual(res["device"], "cuda")
        self.assertEqual(res["compute_type"], "float16")

    def test_cpu_int8_fallback_when_zero_gpus(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=0, device_preference="auto")
        self.assertEqual(res["device"], "cpu")
        self.assertEqual(res["compute_type"], "int8")

    def test_cpu_explicit_preference_overrides_cuda(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=2, device_preference="cpu")
        self.assertEqual(res["device"], "cpu")
        self.assertEqual(res["compute_type"], "int8")

    def test_compute_type_float16_for_cuda(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=4, device_preference="cuda")
        self.assertEqual(res["compute_type"], "float16")

    def test_compute_type_int8_for_cpu(self):
        res = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=0, device_preference="cpu")
        self.assertEqual(res["compute_type"], "int8")

if __name__ == "__main__":
    unittest.main()
