from typing import Optional

class Person:
    def __init__(self, name: str, age: int, email: str):
        self.name = name
        self.age = age
        self.email = email

class PersonBuilder:
    def __init__(self):
        self._data = {}

    def batch(self, person: dict):
        self._data.update(person)
        return self

    def name(self, name: str):
        self._data['name'] = name
        return self

    def age(self, age: int):
        self._data['age'] = age
        return self

    def email(self, email: str):
        self._data['email'] = email
        return self

    def build(self) -> Person:
        return Person(
            name=self._data['name'],
            age=self._data['age'],
            email=self._data['email']
        )
