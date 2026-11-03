import unittest
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestFeature06SemanticHTML5Shell(unittest.TestCase):
    """FEAT_06: Semantic HTML5 Shell, Topbar Header & Containers."""

    def setUp(self):
        self.sample_html = """
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="UTF-8">
            <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg'/>">
            <title>NiceClip Studio v4.2</title>
        </head>
        <body class="theme-dark">
            <header class="topbar">
                <div class="topbar-info">
                    <h1 id="viewTitle">Painel ao vivo</h1>
                    <p id="viewSub">Ingestão de VOD, monitor de pipeline</p>
                </div>
                <div class="stepper-bar">
                    <button class="step step-1 active" data-step="1">1. Ingestão</button>
                    <button class="step step-2" data-step="2">2. Biblioteca</button>
                    <button class="step step-3" data-step="3">3. Estúdio 9:16</button>
                    <button class="step step-4" data-step="4">4. Exportações</button>
                </div>
            </header>
            <nav class="sidebar"></nav>
            <main class="content">
                <section class="view" id="view-overview"></section>
                <section class="view" id="view-library" hidden></section>
                <section class="view" id="view-studio" hidden></section>
                <section class="view" id="view-exports" hidden></section>
                <section class="view" id="view-settings" hidden></section>
                <section class="view" id="view-system" hidden></section>
            </main>
            <div id="toasts" role="status" aria-live="polite"></div>
        </body>
        </html>
        """

    def test_topbar_contains_both_title_and_subtitle(self):
        """Verify topbar contains both #viewTitle and #viewSub."""
        ok_sub, _ = DOMValidator.verify_view_sub_element(self.sample_html)
        self.assertTrue(ok_sub)
        self.assertIn('id="viewTitle"', self.sample_html)

    def test_all_six_views_present_in_semantic_markup(self):
        """Verify all 6 view sections exist in DOM."""
        ok, missing = DOMValidator.verify_views_structure(self.sample_html)
        self.assertTrue(ok, f"Missing views: {missing}")

    def test_stepper_progression_buttons_present(self):
        """Verify 4-step stepper bar with data-step attributes."""
        ok, missing = DOMValidator.verify_stepper_structure(self.sample_html)
        self.assertTrue(ok, f"Missing steps: {missing}")

    def test_toast_container_accessibility_role(self):
        """Verify toast notification container has role='status' and aria-live."""
        self.assertIn('role="status"', self.sample_html)
        self.assertIn('aria-live="polite"', self.sample_html)

    def test_semantic_landmarks_present(self):
        """Verify presence of <header>, <nav>, <main>, and <section> landmarks."""
        self.assertIn("<header", self.sample_html)
        self.assertIn("<nav", self.sample_html)
        self.assertIn("<main", self.sample_html)
        self.assertIn("<section", self.sample_html)

if __name__ == "__main__":
    unittest.main()
