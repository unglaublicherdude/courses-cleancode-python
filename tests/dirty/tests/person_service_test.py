import unittest

from clean_code.dirty.naming.person import defaultPerson
from clean_code.dirty.tests.person_service import PersonService


class TestPersonService(unittest.TestCase):
    def setUp(self):
        self.sut = PersonService()

    def test_should_sign_up_valid_person(self):
        # given
        person = defaultPerson.copy()
        person.update({
            "coreFirstName": "CJ",
            "coreLastName": "Ramone",
        })

        # when
        signed_up_person = self.sut.signUp(person)

        # then
        self.assertEqual(
            signed_up_person["coreFirstName"], person["coreFirstName"])
        self.assertEqual(
            signed_up_person["coreLastName"], person["coreLastName"])
        self.assertEqual(signed_up_person["coreState"], "new")
        self.assertRegex(str(signed_up_person["id"]), r"[0-9]{1,1}")

    def test_should_throw_error_when_signing_up_invalid_person(self):
        # given
        person = defaultPerson.copy()
        person.update({
            "coreFirstName": "P",
            "coreLastName": "Ramone",
        })

        # when/then
        with self.assertRaisesRegex(
            Exception, "First name must be at least 2 characters long"
        ):
            self.sut.signUp(person)


if __name__ == "__main__":
    unittest.main()
