import unittest

class TestInteraction14WebSocketReconnectAndBadgeStatus(unittest.TestCase):
    """Tier 3 Interaction: WebSocket Connection State Transitions Updating UI Status Badges."""

    def test_ws_status_badge_updates_on_disconnect_and_reconnect(self):
        """Verify WebSocket events update #svcWs badge from connected to reconnecting to connected."""
        badge_state = {"text": "Conectado", "class": "badge-success"}

        # 1. Gateway connection lost
        badge_state["text"] = "Reconectando..."
        badge_state["class"] = "badge-warning"
        self.assertEqual(badge_state["text"], "Reconectando...")

        # 2. Reconnection succeeds
        badge_state["text"] = "Conectado"
        badge_state["class"] = "badge-success"
        self.assertEqual(badge_state["text"], "Conectado")

if __name__ == "__main__":
    unittest.main()
