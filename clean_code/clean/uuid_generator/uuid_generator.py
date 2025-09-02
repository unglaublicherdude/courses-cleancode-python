import random
from abc import abstractmethod


class UuidGenerator:
    @abstractmethod
    def create(self) -> str:
        pass


class UuidGeneratorNaiveRandomImpl(UuidGenerator):
    def create(self) -> str:
        return ''.join(self.create_one() for _ in range(32))

    def create_one(self) -> str:
        return format(random.randint(0, 15), 'x')
