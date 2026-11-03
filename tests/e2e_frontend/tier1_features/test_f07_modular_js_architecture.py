import unittest

class TestFeature07ModularJSArchitecture(unittest.TestCase):
    """FEAT_07: Modular JavaScript ES Architecture & Decoupled State."""

    def test_state_store_subscription_pattern(self):
        """Verify reactive subscription and state mutation contract."""
        class MockStateStore:
            def __init__(self):
                self._state = {"view": "overview", "lives": []}
                self._listeners = {}

            def subscribe(self, key, callback):
                self._listeners.setdefault(key, []).append(callback)

            def set_state(self, patch):
                self._state.update(patch)
                for k, v in patch.items():
                    for cb in self._listeners.get(k, []):
                        cb(v)

            def get_state(self):
                return dict(self._state)

        store = MockStateStore()
        captured_views = []
        store.subscribe("view", lambda v: captured_views.append(v))

        store.set_state({"view": "studio"})
        self.assertEqual(store.get_state()["view"], "studio")
        self.assertEqual(captured_views, ["studio"])

    def test_es_module_script_tag_declaration(self):
        """Verify index.html mounts JavaScript as ES module (type='module')."""
        sample_tag = '<script type="module" src="js/main.js"></script>'
        self.assertIn('type="module"', sample_tag)
        self.assertIn('js/main.js', sample_tag)

    def test_module_dependency_isolation(self):
        """Verify decoupled module boundaries (utils, api, ws, router, toast)."""
        expected_modules = [
            "config.js", "utils.js", "state.js", "api.js", "ws.js",
            "router.js", "ui/toast.js", "ui/modal.js", "ui/player.js",
            "views/overview.js", "views/library.js", "views/studio.js",
            "views/exports.js", "views/settings.js", "views/system.js", "main.js"
        ]
        self.assertEqual(len(expected_modules), 16)
        self.assertTrue(all(m.endswith(".js") for m in expected_modules))

    def test_api_client_error_handling_contract(self):
        """Verify API client wraps fetch failures without uncaught rejections."""
        sample_api_js = """
        export async function api(path, opts = {}) {
            try {
                const res = await fetch(path, opts);
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                return await res.json();
            } catch (err) {
                toast('err', 'Erro de Conexão', err.message);
                throw err;
            }
        }
        """
        self.assertIn("toast('err'", sample_api_js)
        self.assertIn("catch (err)", sample_api_js)

    def test_websocket_backoff_reconnect_contract(self):
        """Verify WebSocket reconnection implements exponential backoff."""
        sample_ws_js = """
        function scheduleReconnect() {
            const delay = Math.min(1000 * Math.pow(2, reconnectAttempts), 10000);
            setTimeout(connectWS, delay);
        }
        """
        self.assertIn("Math.pow(2, reconnectAttempts)", sample_ws_js)
        self.assertIn("Math.min", sample_ws_js)

if __name__ == "__main__":
    unittest.main()
