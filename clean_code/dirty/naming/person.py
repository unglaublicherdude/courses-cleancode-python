from dataclasses import dataclass


@dataclass
class Person:
    id: str
    core_first_name: str
    core_last_name: str
    core_state: str
    addr_street_and_no: str
    addr_zip_and_city: str
    addr_state: str


default_person = Person(
    id="",
    core_first_name="",
    core_last_name="",
    core_state="",
    addr_street_and_no="",
    addr_zip_and_city="",
    addr_state=""
)
