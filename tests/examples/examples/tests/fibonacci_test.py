import unittest
from clean_code.examples.tests.fibonacci import Fibonacci


class TestFibonacci(unittest.TestCase):
    def setUp(self):
        self.fibonacci = Fibonacci()

    def test_index_0(self):
        self.assertEqual(self.fibonacci.calculate(0), 0)

    def test_index_1(self):
        self.assertEqual(self.fibonacci.calculate(1), 1)

    def test_index_2(self):
        self.assertEqual(self.fibonacci.calculate(2), 1)

    def test_index_3(self):
        self.assertEqual(self.fibonacci.calculate(3), 2)

    def test_index_5(self):
        self.assertEqual(self.fibonacci.calculate(5), 5)

    def test_index_7(self):
        self.assertEqual(self.fibonacci.calculate(7), 13)

    def test_index_19(self):
        self.assertEqual(self.fibonacci.calculate(19), 4181)

    def test_index_30(self):
        self.assertEqual(self.fibonacci.calculate(30), 832040)

    def test_index_46(self):
        self.assertEqual(self.fibonacci.calculate(46), 1836311903)

    def test_index_none(self):
        with self.assertRaises(ValueError) as cm:
            self.fibonacci.calculate(None)
        self.assertEqual(str(cm.exception), "index must not be None")

    def test_index_negative(self):
        with self.assertRaises(ValueError) as cm:
            self.fibonacci.calculate(-1)
        self.assertEqual(str(cm.exception), "index must not be negative")

    def test_index_too_large(self):
        with self.assertRaises(ValueError) as cm:
            self.fibonacci.calculate(47)
        self.assertEqual(str(cm.exception),
                         "index must not be greater than 46")

    def test_index_not_integer(self):
        with self.assertRaises(ValueError) as cm:
            self.fibonacci.calculate("foo")
        self.assertEqual(str(cm.exception), "index must be an integer")


if __name__ == "__main__":
    unittest.main()
