import unittest

from fastapi.testclient import TestClient

from day11.main import (
    app,
    conversations,
    save_conversations,
    load_conversations
)

client = TestClient(app)


class TestConversationState(unittest.TestCase):

    def setUp(self):

        conversations.clear()
        save_conversations()

    def test_create_conversation(self):

        response = client.post(
            "/chat",
            json={"message": "Where is my order?"}
        )

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            response.json()["conversation_id"]
        )

    def test_missing_order_id(self):

        response = client.post(
            "/chat",
            json={"message": "Where is my order?"}
        )

        self.assertEqual(
            response.json()["state"]["awaiting_order_id"],
            True
        )

    def test_multi_turn_conversation(self):

        response = client.post(
            "/chat",
            json={"message": "Where is my order?"}
        )

        conversation_id = response.json()["conversation_id"]

        response = client.post(
            "/chat",
            json={
                "message": "A1042",
                "conversation_id": conversation_id
            }
        )

        self.assertIn(
            "Shipped",
            response.json()["response"]
        )

    def test_followup_question(self):

        response = client.post(
            "/chat",
            json={"message": "Track order A1042"}
        )

        conversation_id = response.json()["conversation_id"]

        response = client.post(
            "/chat",
            json={
                "message": "Which courier?",
                "conversation_id": conversation_id
            }
        )

        self.assertIn(
            "BlueDart",
            response.json()["response"]
        )

    def test_conversation_history(self):

        response = client.post(
            "/chat",
            json={"message": "Track order A1042"}
        )

        conversation_id = response.json()["conversation_id"]

        response = client.get(
            f"/conversations/{conversation_id}"
        )

        self.assertEqual(response.status_code, 200)

        self.assertGreater(
            len(response.json()["history"]),
            0
        )

    def test_persistence(self):

        response = client.post(
            "/chat",
            json={"message": "Track order A1042"}
        )

        conversation_id = response.json()["conversation_id"]

        save_conversations()

        conversations.clear()

        load_conversations()

        self.assertIn(
            conversation_id,
            conversations
        )

    def test_unknown_conversation(self):

        response = client.post(
            "/chat",
            json={
                "message": "Hello",
                "conversation_id": "invalid123"
            }
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()