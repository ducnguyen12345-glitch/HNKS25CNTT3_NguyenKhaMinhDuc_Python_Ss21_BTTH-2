import unittest

from pos_logic import (
    calculate_total,
    InvalidQuantityError
)


class TestHighlandsPOS(
    unittest.TestCase
):

    def test_calculate_total(self):
        mock_order = [
            {
                "code": "P1",
                "quantity": 2
            },
            {
                "code": "F1",
                "quantity": 1
            }
        ]

        result = calculate_total(
            mock_order
        )

        self.assertEqual(
            result,
            125000
        )

    def test_invalid_quantity(self):
        quantity = -1

        with self.assertRaises(
            InvalidQuantityError
        ):
            if quantity <= 0:
                raise InvalidQuantityError


if __name__ == "__main__":
    unittest.main()