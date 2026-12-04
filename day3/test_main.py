import unittest

from main import get_order


class TestGetOrder(unittest.TestCase):

    def test_existing_order(self):
        result = get_order("A1042")

        self.assertEqual(
            result["status"],
            "Shipped"
        )

    def test_delivered_order(self):
        result = get_order("A1043")

        self.assertEqual(
            result["status"],
            "Delivered"
        )

    def test_invalid_order(self):
        result = get_order("A9999")

        self.assertIn("error", result)

    def test_empty_order_id(self):
        result = get_order("")

        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()