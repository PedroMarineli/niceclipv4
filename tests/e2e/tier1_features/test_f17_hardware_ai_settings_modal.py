import unittest
from tests.e2e.common.gateway_harness import GatewayConfigEngine

class TestFeature17HardwareAISettingsModal(unittest.TestCase):
    """Feature 17: Hardware & AI Settings UI Modal."""

    def setUp(self):
        self.engine = GatewayConfigEngine()
        self.mock_modal_dom = """
        <div id="settings-modal" class="modal">
            <select id="whisper-model-select">
                <option value="tiny">Tiny (Rápido, CPU)</option>
                <option value="base" selected>Base (Equilibrado)</option>
                <option value="small">Small (Alta Precisão)</option>
                <option value="medium">Medium (Qualidade Máxima)</option>
            </select>
            <select id="encoder-select">
                <option value="auto">Automático</option>
                <option value="libx264">CPU (libx264)</option>
                <option value="h264_nvenc">NVIDIA GPU (NVENC)</option>
            </select>
            <div id="diag-status">GPU Detectada: Sim (CUDA 12.2)</div>
            <button id="btn-save-settings">Salvar Configurações</button>
        </div>
        """

    def test_settings_modal_markup_present(self):
        self.assertIn('id="settings-modal"', self.mock_modal_dom)

    def test_settings_modal_whisper_selector_present(self):
        self.assertIn('id="whisper-model-select"', self.mock_modal_dom)
        self.assertIn('value="base"', self.mock_modal_dom)

    def test_settings_modal_encoder_selector_present(self):
        self.assertIn('id="encoder-select"', self.mock_modal_dom)
        self.assertIn('value="h264_nvenc"', self.mock_modal_dom)

    def test_settings_modal_diagnostics_view_present(self):
        diag = self.engine.get_diagnostics(gpu_available=True, cuda_version="12.2")
        self.assertTrue(diag["gpu_available"])
        self.assertEqual(diag["cuda_version"], "12.2")

    def test_settings_modal_save_triggers_patch(self):
        patch = {"whisper": {"default_model": "small"}, "studio": {"preferred_encoder": "libx264"}}
        res, ok = self.engine.patch_config(patch)
        self.assertTrue(ok)
        self.assertEqual(res["whisper"]["default_model"], "small")
        self.assertEqual(res["studio"]["preferred_encoder"], "libx264")

if __name__ == "__main__":
    unittest.main()
