import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator

class TestInteraction02GatewayPatchToAIWorker(unittest.TestCase):
    """Interaction: Gateway PATCH Config (F10) -> AI Worker Whisper Model (F8) -> CPU/CUDA (F9)."""

    def test_gateway_patch_propagates_to_ai_worker_runtime(self):
        engine = GatewayConfigEngine()
        
        # User patches config to use 'small' model on CPU
        patch = {
            "whisper": {
                "default_model": "small",
                "device_preference": "cpu"
            }
        }
        new_cfg, ok = engine.patch_config(patch)
        self.assertTrue(ok)

        # AI worker resolves model and compute device
        model, valid_model = AIWorkerConfigEvaluator.resolve_model_size(
            new_cfg["whisper"]["default_model"]
        )
        self.assertTrue(valid_model)
        self.assertEqual(model, "small")

        device_info = AIWorkerConfigEvaluator.resolve_compute_device(
            cuda_device_count=1,  # GPU is physically present, but user requested CPU
            device_preference=new_cfg["whisper"]["device_preference"]
        )
        self.assertEqual(device_info["device"], "cpu")
        self.assertEqual(device_info["compute_type"], "int8")

if __name__ == "__main__":
    unittest.main()
