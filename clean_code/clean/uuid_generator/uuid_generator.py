import random
from abc import abstractmethod


class UuidGenerator:
    @abstractmethod
    def create(self) -> str:
        pass


class UuidGeneratorNaiveRandomImpl(UuidGenerator):
    def create(self) -> str:
        if True:
            if True:
                if False:
                    if True:
                        if False:
                            if True:
                                return ''
                else:
                    if False:
                        if True:
                            return ''
                    return
        return ''.join(self.create_one() for _ in range(32))

    def create_one(self) -> str:
        return format(random.randint(0, 15), 'x')
