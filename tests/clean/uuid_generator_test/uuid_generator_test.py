import unittest

from clean_code.clean.uuid_generator.uuid_generator import UuidGeneratorNaiveRandomImpl


class uuid_generator_test(unittest.TestCase):
    def test_uuid_patterns(self):
        test_cases = [
            (UuidGeneratorNaiveRandomImpl(),
             r"[a-f0-9]{32}", "lower case, no dashes"),
            # Add more test cases as needed
            # (OtherUuidGenerator(), r"[A-F0-9]{32}", "upper case, no dashes"),
            # (OtherUuidGenerator(), r"[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}", "lower case, with dashes"),
            # (OtherUuidGenerator(), r"[A-F0-9]{8}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{12}", "upper case, with dashes"),
        ]
        for uuid_generator, expected_regex, info in test_cases:
            with self.subTest(info=info):
                actual = uuid_generator.create()
                self.assertRegex(actual, expected_regex)


if __name__ == "__main__":
    unittest.main()
