import unittest

import day12.main as main

from fastapi.testclient import TestClient


client = TestClient(main.app)


class TestFailureHandling(unittest.TestCase):

    def setUp(self):

        main.notification_store.clear()

        main.notification_execution_count = 0

    def test_successful_order_lookup(self):

        response = client.get("/orders/A1042")

        self.assertEqual(response.status_code, 200)

        self.assertTrue(response.json()["success"])

    def test_order_not_found(self):

        response = client.get("/orders/A9999")

        self.assertEqual(response.status_code, 404)

    def test_timeout_retry_failure(self):

        response = client.get("/orders/A5000")

        self.assertEqual(response.status_code, 503)

    def test_database_connection_failure(self):

        response = client.get("/orders/A9000")

        self.assertEqual(response.status_code, 503)

    def test_malformed_llm_response(self):

        response = client.post(
            "/llm/validate",
            json={
                "model_output": "This is not JSON"
            }
        )

        self.assertEqual(response.status_code, 502)

    def test_invalid_llm_schema(self):

        response = client.post(
            "/llm/validate",
            json={
                "model_output": (
                    '{"intent":"invalid","confidence":0.9}'
                )
            }
        )

        self.assertEqual(response.status_code, 502)

    def test_duplicate_tool_execution(self):

        headers = {
            "Idempotency-Key": "notify-001"
        }

        payload = {
            "customer_id": "C101",
            "message": "Order shipped"
        }

        first = client.post(
            "/tools/notify",
            headers=headers,
            json=payload
        )

        second = client.post(
            "/tools/notify",
            headers=headers,
            json=payload
        )

        self.assertEqual(first.status_code, 200)

        self.assertEqual(second.status_code, 200)

        self.assertFalse(first.json()["duplicate"])

        self.assertTrue(second.json()["duplicate"])

        self.assertEqual(
            main.notification_execution_count,
            1
        )

    def test_health_check(self):

        response = client.get("/health")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["status"],
            "healthy"
        )


if __name__ == "__main__":

    unittest.main()