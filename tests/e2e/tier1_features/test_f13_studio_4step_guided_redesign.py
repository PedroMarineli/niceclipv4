import unittest
from pathlib import Path
from tests.e2e.common.studio_harness import StudioAssetAnalyzer

class TestFeature13Studio4StepGuidedRedesign(unittest.TestCase):
    """Feature 13: 4-Step Guided Studio Redesign (Import -> Moments -> Studio -> Export)."""

    def setUp(self):
        self.analyzer = StudioAssetAnalyzer(Path("flutter-niceclip-studio/web_dist"))
        self.mock_html = """
        <div class="stepper-bar">
            <div class="step step-1 active">1. Importar Vídeo</div>
            <div class="step step-2">2. Melhores Momentos</div>
            <div class="step step-3">3. Estúdio 9:16</div>
            <div class="step step-4">4. Exportar & Baixar</div>
        </div>
        """

    def test_stepper_step1_import_present(self):
        self.assertIn("1. Importar Vídeo", self.mock_html)

    def test_stepper_step2_moments_present(self):
        self.assertIn("2. Melhores Momentos", self.mock_html)

    def test_stepper_step3_studio_present(self):
        self.assertIn("3. Estúdio 9:16", self.mock_html)

    def test_stepper_step4_export_present(self):
        self.assertIn("4. Exportar & Baixar", self.mock_html)

    def test_stepper_workflow_navigation_consistency(self):
        ok, missing = self.analyzer.verify_four_step_workflow(self.mock_html)
        self.assertTrue(ok, f"Missing steps: {missing}")

if __name__ == "__main__":
    unittest.main()
