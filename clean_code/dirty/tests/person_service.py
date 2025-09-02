from clean_code.dirty.naming.person import Person


class PersonService:
    def sign_up(self, person: Person) -> Person:
        if len(person.core_first_name) < 2:
            raise ValueError("First name must be at least 2 characters long")
        person.core_state = "new"
        person.id = "1"
        return person
