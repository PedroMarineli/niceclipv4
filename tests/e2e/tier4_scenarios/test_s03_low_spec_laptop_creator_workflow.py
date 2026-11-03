import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine
from tests.e2e.common.ai_harness import AIWorkerConfigEvaluator
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestScenario03LowSpecLaptopCreatorWorkflow(unittest.TestCase):
    """
    Scenario 3: Low-Resource Laptop Creator Workflow.
    - 0 CUDA GPUs detected.
    - Gateway auto-selects CPU int8 for Faster-Whisper.
    - User selects 'tiny' model for high speed.
    - Render engine executes ultrafast libx264.
    """

    def test_low_spec_laptop_workflow(self):
        engine = GatewayConfigEngine()

        # 1. System diagnostics detects CPU-only
        diag = engine.get_diagnostics(gpu_available=False)
        self.assertFalse(diag["gpu_available"])
        self.assertEqual(diag["compute_device"], "cpu")
        self.assertEqual(diag["recommended_encoder"], "libx264")

        # 2. User configures Whisper tiny model
        engine.patch_config({
            "whisper": {"default_model": "tiny", "device_preference": "auto"},
            "studio": {"preferred_encoder": "auto"}
        })
        cfg = engine.get_config()

        # 3. AI Worker resolves CPU int8 execution
        ai_device = AIWorkerConfigEvaluator.resolve_compute_device(cuda_device_count=0)
        self.assertEqual(ai_device["device"], "cpu")
        self.assertEqual(ai_device["compute_type"], "int8")

        # 4. Render engine selects libx264
        encoder = RenderEngineSimulator.select_encoder(
            requested_engine=cfg["studio"]["preferred_encoder"],
            nvenc_available=False
        )
        self.assertEqual(encoder, "libx264")

if __name__ == "__main__":
    unittest.main()
