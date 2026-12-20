import unittest

from pricing import apply_discount, order_total


class PricingTest(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(apply_discount(10.00, 0), 10.00)

    def test_simple_discount(self):
        self.assertEqual(apply_discount(20.00, 25), 15.00)

    def test_order_total(self):
        self.assertEqual(order_total([(10.00, 2, 0), (20.00, 1, 25)]), 35.00)


if __name__ == "__main__":
    unittest.main()
