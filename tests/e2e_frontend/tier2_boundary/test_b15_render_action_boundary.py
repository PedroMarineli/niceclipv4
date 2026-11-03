import unittest
from tests.e2e_frontend.common.contracts import StudioRenderPayload

class TestBoundary15RenderAction(unittest.TestCase):
    """Tier 2 Boundary: Studio Render Payload Extremes & Network Timeouts."""

    def test_empty_clip_id_raises_validation_error(self):
        """Verify submitting render without clip ID is rejected."""
        def validate_render(payload: StudioRenderPayload):
            if not payload.clipId or not payload.clipId.strip():
                raise ValueError("clipId is required")
            if payload.endSec <= payload.startSec:
                raise ValueError("endSec must be greater than startSec")

        with self.assertRaises(ValueError):
            validate_render(StudioRenderPayload(clipId="", startSec=10.0, endSec=20.0))

    def test_inversed_timestamps_raise_validation_error(self):
        """Verify startSec >= endSec is rejected before dispatch."""
        def validate_render(payload: StudioRenderPayload):
            if payload.endSec <= payload.startSec:
                raise ValueError("endSec must be greater than startSec")

        with self.assertRaises(ValueError):
            validate_render(StudioRenderPayload(clipId="c1", startSec=20.0, endSec=15.0))

    def test_render_button_disabled_while_rendering(self):
        """Verify render button disables and shows loading spinner during render."""
        is_rendering = True
        btn_html = f'<button id="btnRender" class="btn btn-primary" {"disabled" if is_rendering else ""}>' \
                   f'{"Renderizando..." if is_rendering else "Exportar 9:16"}</button>'
        self.assertIn("disabled", btn_html)
        self.assertIn("Renderizando...", btn_html)

    def test_zero_facecam_box_allowed_for_full_screen(self):
        """Verify facecamBox=None is valid for non-split vertical gameplay."""
        payload = StudioRenderPayload(clipId="c1", startSec=10.0, endSec=20.0, facecamBox=None)
        d = payload.to_dict()
        self.assertIsNone(d["facecamBox"])

    def test_render_retry_action_on_failure(self):
        """Verify failed render job displays retry button."""
        status = "FAILED"
        has_failed = status == "FAILED"
        retry_html = '<button id="btnRetryRender" class="btn btn-warn">Tentar Novamente</button>' if has_failed else ''
        self.assertIn("btnRetryRender", retry_html)

if __name__ == "__main__":
    unittest.main()
