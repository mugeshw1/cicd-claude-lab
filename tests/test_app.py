import unittest
from app import total


class TotalTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total(10, 3), 30)

    def test_negative(self):
        with self.assertRaises(ValueError):
            total(-1, 3)
