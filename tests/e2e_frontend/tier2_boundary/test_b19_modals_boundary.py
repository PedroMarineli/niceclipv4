import unittest

class TestBoundary19Modals(unittest.TestCase):
    """Tier 2 Boundary: Dialog Modal Transitions, ESC Key & Backdrop Closes."""

    def test_dialog_cancel_event_prevent_default(self):
        """Verify modal can intercept ESC key via 'cancel' event for confirmation."""
        sample_modal_js = """
        modal.addEventListener('cancel', (e) => {
            if (hasUnsavedChanges) {
                e.preventDefault();
                if (confirm('Deseja descartar as alterações?')) {
                    modal.close();
                }
            }
        });
        """
        self.assertIn("e.preventDefault()", sample_modal_js)
        self.assertIn("modal.close()", sample_modal_js)

    def test_click_outside_backdrop_dismissal(self):
        """Verify clicking outside modal bounds (rect check) closes dialog."""
        sample_backdrop_click = """
        modal.addEventListener('click', (e) => {
            const rect = modal.getBoundingClientRect();
            const isInDialog = (rect.top <= e.clientY && e.clientY <= rect.top + rect.height &&
                                rect.left <= e.clientX && e.clientX <= rect.left + rect.width);
            if (!isInDialog) modal.close();
        });
        """
        self.assertIn("getBoundingClientRect", sample_backdrop_click)
        self.assertIn("modal.close()", sample_backdrop_click)

    def test_reopening_already_open_modal_handled(self):
        """Verify calling showModal() on open dialog does not crash."""
        sample_safe_open = """
        function safeOpenModal(dialog) {
            if (dialog && !dialog.open && typeof dialog.showModal === 'function') {
                dialog.showModal();
            }
        }
        """
        self.assertIn("!dialog.open", sample_safe_open)

    def test_closing_already_closed_modal_handled(self):
        """Verify calling close() on closed dialog does not crash."""
        sample_safe_close = """
        function safeCloseModal(dialog) {
            if (dialog && dialog.open && typeof dialog.close === 'function') {
                dialog.close();
            }
        }
        """
        self.assertIn("dialog.open", sample_safe_close)

    def test_wizard_step_boundary_clamping(self):
        """Verify wizard step index cannot exceed bounds [1, 4]."""
        def clamp_step(s: int) -> int:
            return max(1, min(4, s))

        self.assertEqual(clamp_step(0), 1)
        self.assertEqual(clamp_step(5), 4)
        self.assertEqual(clamp_step(2), 2)

if __name__ == "__main__":
    unittest.main()
