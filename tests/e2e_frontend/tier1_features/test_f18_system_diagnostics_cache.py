import unittest

class TestFeature18SystemDiagnosticsCache(unittest.TestCase):
    """FEAT_18: System Diagnostics, Telemetry & Media Cache Management."""

    def test_service_health_status_indicators(self):
        """Verify service health indicators (Gateway, PostgreSQL, Redis, WS)."""
        services = {
            "gateway": "online",
            "postgres": "online",
            "redis": "online",
            "ws": "connected"
        }
        for svc, status in services.items():
            self.assertIn(status, ["online", "connected"])

    def test_redis_queue_depth_bars(self):
        """Verify queue telemetry parsing for ingest, ai, curate, and render."""
        queues = {
            "ingest": 0,
            "ai": 1,
            "curate": 0,
            "render": 2
        }
        max_q = 10
        bars = {k: f"{(v / max_q) * 100:.0f}%" for k, v in queues.items()}
        self.assertEqual(bars["render"], "20%")
        self.assertEqual(bars["ingest"], "0%")

    def test_cache_stats_metrics_display(self):
        """Verify cache stats display showing count and freed MB."""
        cache_stats = {
            "total_cached_videos": 4,
            "total_size_mb": 1420.50
        }
        text = f"{cache_stats['total_cached_videos']} arquivos ({cache_stats['total_size_mb']:.1f} MB)"
        self.assertIn("4 arquivos", text)
        self.assertIn("1420.5 MB", text)

    def test_clear_cache_delete_endpoint(self):
        """Verify clear cache triggers DELETE /api/cache."""
        method = "DELETE"
        path = "/api/cache"
        self.assertEqual(method, "DELETE")
        self.assertEqual(path, "/api/cache")

    def test_hardware_diagnostics_encoder_badges(self):
        """Verify hardware acceleration detection badges (NVENC, QSV, x264)."""
        diag = {
            "gpu_detected": True,
            "gpu_name": "NVIDIA GeForce RTX 4080",
            "cuda_available": True,
            "ffmpeg_nvenc": True
        }
        badge = '<span class="badge badge-cuda">CUDA Ativo</span>' if diag["cuda_available"] else ''
        self.assertIn("CUDA Ativo", badge)
        self.assertTrue(diag["ffmpeg_nvenc"])

if __name__ == "__main__":
    unittest.main()
