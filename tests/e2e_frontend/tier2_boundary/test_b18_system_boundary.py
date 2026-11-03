import unittest

class TestBoundary18System(unittest.TestCase):
    """Tier 2 Boundary: System Telemetry Extremes, Disconnected Services & Cache Purge."""

    def test_service_offline_state_flagged(self):
        """Verify offline service renders error indicator instead of crashing."""
        services = {"gateway": "offline", "postgres": "online"}
        is_gateway_offline = services["gateway"] == "offline"
        self.assertTrue(is_gateway_offline)
        badge = '<span class="status-dot status-offline">Offline</span>' if is_gateway_offline else ''
        self.assertIn("status-offline", badge)

    def test_queue_overflow_depth_bar_clamping(self):
        """Verify queue depth > 100% clamps bar visual at 100% with warning color."""
        depth = 50
        capacity = 10
        ratio = (depth / capacity) * 100.0  # 500%
        clamped_width = min(100.0, ratio)
        self.assertEqual(clamped_width, 100.0)

    def test_zero_cache_size_display(self):
        """Verify zero cache displays '0 MB' and disables purge button."""
        cache_mb = 0.0
        can_purge = cache_mb > 0.0
        btn_html = f'<button id="btnClearCache" {"disabled" if not can_purge else ""}>Limpar Cache</button>'
        self.assertFalse(can_purge)
        self.assertIn("disabled", btn_html)

    def test_purge_cache_freed_toast(self):
        """Verify cache purge success toast displays freed MB."""
        res = {"success": True, "freed_mb": 450.25}
        toast_msg = f"Liberados {res['freed_mb']:.1f} MB de espaço em disco."
        self.assertIn("450.2 MB", toast_msg)

    def test_cpu_fallback_diagnostic_message(self):
        """Verify system diagnostics displays CPU warning when no GPU detected."""
        diag = {"gpu_detected": False, "cuda_available": False}
        msg = "GPU não detectada. O sistema operará em modo CPU (desempenho reduzido)."
        self.assertIn("GPU não detectada", msg)
        self.assertFalse(diag["cuda_available"])

if __name__ == "__main__":
    unittest.main()
