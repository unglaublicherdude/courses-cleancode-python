import unittest
from clean_code.examples.switchex import Switch


class SwitchTest(unittest.TestCase):
    def setUp(self):
        self.sut = Switch()

    def test_get_hero(self):
        test_cases = [
            ("", "Aquaman"),
            ("unknown", "Aquaman"),
            ("wind", "Storm"),
            ("laser", "Cyclops"),
        ]
        for power, expected in test_cases:
            with self.subTest(power=power):
                self.assertEqual(self.sut.getHero(power), expected)


if __name__ == "__main__":
    unittest.main()
