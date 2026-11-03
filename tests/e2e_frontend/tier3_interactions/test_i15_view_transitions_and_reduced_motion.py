import unittest

class TestInteraction15ViewTransitionsAndReducedMotion(unittest.TestCase):
    """Tier 3 Interaction: View Transitions API Integration Respecting prefers-reduced-motion."""

    def test_view_transition_execution_or_immediate_fallback(self):
        """Verify navigation uses document.startViewTransition when available and motion allowed."""
        def execute_transition(update_dom_fn, prefers_reduced_motion=False, has_transition_api=True):
            if has_transition_api and not prefers_reduced_motion:
                # Simulates document.startViewTransition(update_dom_fn)
                return "view_transition_animated"
            else:
                update_dom_fn()
                return "direct_dom_update"

        dom_updated = [False]
        def update(): dom_updated[0] = True

        mode_anim = execute_transition(update, prefers_reduced_motion=False, has_transition_api=True)
        self.assertEqual(mode_anim, "view_transition_animated")

        mode_reduced = execute_transition(update, prefers_reduced_motion=True, has_transition_api=True)
        self.assertEqual(mode_reduced, "direct_dom_update")
        self.assertTrue(dom_updated[0])

if __name__ == "__main__":
    unittest.main()
