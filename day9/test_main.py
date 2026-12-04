
import unittest

from day9.main import (
    classify_intent,
    extract_order_id,
    get_order,
    create_state
)


class TestCommerceIQAgent(unittest.TestCase):

    def test_order_status_intent(self):
        self.assertEqual(
            classify_intent("What is the status of order A1042?"),
            "order_status"
        )

    def test_policy_intent(self):
        self.assertEqual(
            classify_intent("Can I return a damaged product?"),
            "policy_question"
        )

    def test_unknown_intent(self):
        self.assertEqual(
            classify_intent("Tell me a joke"),
            "unknown"
        )

    def test_extract_order_id(self):
        self.assertEqual(
            extract_order_id("Track order A1042"),
            "A1042"
        )

    def test_missing_order_id(self):
        self.assertIsNone(
            extract_order_id("Where is my order?")
        )

    def test_existing_order(self):
        result = get_order("A1042")

        self.assertTrue(result["success"])
        self.assertEqual(
            result["data"]["status"],
            "Shipped"
        )

    def test_invalid_order(self):
        result = get_order("A9999")

        self.assertFalse(result["success"])

    def test_explicit_state(self):
        state = create_state("Where is order A1042?")

        self.assertEqual(state["intent"], None)
        self.assertEqual(state["answer"], "")


if __name__ == "__main__":
    unittest.main()
