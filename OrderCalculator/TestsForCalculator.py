import unittest
from Order_Calculator import OrderCalculator


class TestOrderCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = OrderCalculator()

    def test_normal_order(self):
        self.assertEqual(
            self.calculator.calculateTotal(150, 2), 300
        )

    def test_quantity_one(self):
        self.assertEqual(
            self.calculator.calculateTotal(150, 1), 150
        )

    def test_quantity_zero(self):
        self.assertEqual(
            self.calculator.calculateTotal(150, 0), 0
        )

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            self.calculator.calculateTotal(-10, 2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.calculator.calculateTotal(150, -2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
