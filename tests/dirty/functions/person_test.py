import unittest
from clean_code.dirty.functions.person import PersonBuilder


class TestPersonBuilder(unittest.TestCase):
    def test_just_a_demo(self):
        actual1 = PersonBuilder().name("a").age(42).email("a@b.com").build()
        expected1 = {
            "name": "a",
            "age": 42,
            "email": "a@b.com",
        }
        self.assertEqual(actual1, expected1)

        actual2 = PersonBuilder().name("b").batch(actual1).build()
        expected2 = {
            "name": "a",
            "age": 42,
            "email": "a@b.com",
        }
        self.assertEqual(actual2, expected2)


if __name__ == "__main__":
    unittest.main()
