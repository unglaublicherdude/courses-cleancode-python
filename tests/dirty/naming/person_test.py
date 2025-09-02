import unittest

from clean_code.dirty.naming.person import Person


class TestPerson(unittest.TestCase):
    def test_person(self):
        person = Person(
            id="",
            coreFirstName="Kim",
            coreLastName="Gordon",
            coreState="active",
            addrStreetAndNo="Penny Lane",
            addrZipAndCity="Beverly Bills, 90210",
            addrState="California"
        )

        self.assertEqual(person.coreFirstName, "Kim")
        self.assertEqual(person.coreLastName, "Gordon")
        self.assertEqual(person.coreState, "active")
        self.assertEqual(person.addrStreetAndNo, "Penny Lane")
        self.assertEqual(person.addrZipAndCity, "Beverly Bills, 90210")
        self.assertEqual(person.addrState, "California")


if __name__ == "__main__":
    unittest.main()
