class User:
    def __init__(self, salary=666):
        self.salary = salary


class Company:
    def __init__(self, name):
        self.name = name


class Vertical:
    def two(self, user: User = None, company: Company = None):
        stuff = None
        if user is None:
            if company is None:
                stuff = "default"
            else:
                stuff = f"{company.name} employee"
        elif user.salary < 100_000:
            stuff = "staff"
        else:
            stuff = "manager"
        return stuff
