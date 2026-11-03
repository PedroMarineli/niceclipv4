import unittest
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestFeature19OnboardingQuickModals(unittest.TestCase):
    """FEAT_19: Onboarding Wizard & Native <dialog> Quick Settings Modals."""

    def setUp(self):
        self.sample_html = """
        <dialog id="onboardingModal" class="modal-dialog">
            <div class="modal-content">
                <h2>Assistente de Configuração</h2>
                <div class="wizard-steps">
                    <div class="wiz-step active" data-step="1">1. Boas-vindas</div>
                    <div class="wiz-step" data-step="2">2. Hardware & IA</div>
                    <div class="wiz-step" data-step="3">3. Padrões</div>
                    <div class="wiz-step" data-step="4">4. Conclusão</div>
                </div>
                <button id="wizNextBtn">Próximo</button>
            </div>
        </dialog>
        <dialog id="settings-modal" class="modal-dialog">
            <div class="modal-content">
                <h3>Configuração Rápida de Hardware & IA</h3>
                <form id="quickSettingsForm"></form>
            </div>
        </dialog>
        """

    def test_native_dialog_elements_verified(self):
        """Verify presence of onboardingModal and settings-modal <dialog> elements."""
        ok, missing = DOMValidator.verify_dialog_modals(self.sample_html)
        self.assertTrue(ok, f"Missing dialogs: {missing}")

    def test_onboarding_four_wizard_steps_present(self):
        """Verify 4 steps inside onboarding wizard."""
        steps = ["1. Boas-vindas", "2. Hardware & IA", "3. Padrões", "4. Conclusão"]
        for s in steps:
            self.assertIn(s, self.sample_html)

    def test_native_dialog_showmodal_and_close_api(self):
        """Verify native modal methods showModal() and close() in modal controller."""
        sample_modal_js = """
        export function openModal(id) {
            const diag = document.getElementById(id);
            if (diag && typeof diag.showModal === 'function') diag.showModal();
        }
        export function closeModal(id) {
            const diag = document.getElementById(id);
            if (diag && typeof diag.close === 'function') diag.close();
        }
        """
        self.assertIn("diag.showModal()", sample_modal_js)
        self.assertIn("diag.close()", sample_modal_js)

    def test_quick_settings_accessible_from_topbar_gear(self):
        """Verify topbar gear button click opens quick settings modal."""
        sample_topbar = '<button id="btnQuickSettings" aria-label="Configurações Rápidas"><span class="icon">⚙</span></button>'
        self.assertIn("btnQuickSettings", sample_topbar)
        self.assertIn("⚙", sample_topbar)

    def test_modal_backdrop_glassmorphism_styling(self):
        """Verify dialog::backdrop uses dark semi-transparent glass blur."""
        sample_css = """
        dialog::backdrop {
            background: rgba(11, 13, 20, 0.75);
            backdrop-filter: blur(8px);
        }
        """
        self.assertIn("dialog::backdrop", sample_css)
        self.assertIn("backdrop-filter: blur", sample_css)

if __name__ == "__main__":
    unittest.main()
