# Etapas do código:
# 1. criar a dataclass Person
# 2. criar a classe Address e compor com a classe Person
# 3. em Person, Address será um dict indexado, vamos usar TypeAlias com 'type'
# 4. criar um BaseAddress com ABC com pelo menos um @bstractmethod
# 5. criar address que herda de BaseAddress e implementa o metodo abstrato
# 6. usar @override para garantir a assinatura correta
# 7. criar CacheAddress com padrão Singleton por cache
# 8. usar @final, ClassVar e self para tipagem correta

from __future__ import annotations  # para utilizar antes classes criadas depois

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import ClassVar, Self, final, override


class BaseAddress(ABC):  # 4 / classe abstrata com o metodo abstrato
    def __init__(self, street: str, number: int) -> None:
        self.street: str = street
        self.number: int = number

    @abstractmethod
    def get_full_address(self) -> str: ...

    def __repr__(self) -> str:
        cls_name = self.__class__.__name__
        attrs_list = [f"{k}={v!r}" for k, v in vars(self).items()]
        attrs_str = ", ".join(attrs_list)
        return f"{cls_name}({attrs_str})"


class Address(BaseAddress):  # 2/5
    @override  # 6 / sobrescrevendo o metodo
    def get_full_address(self) -> str:
        return f"{self.street} {self.number}"


@final  # 8 / essa classe não pode derivar outras classes
class CacheAddress(Address):  # 7
    _cache: ClassVar[dict[str, Self]] = {}  # 8

    def __new__(cls, street: str, number: int) -> Self:  # 8
        fake_id = f"{street}{number}".lower().replace(" ", "")

        if fake_id in cls._cache:
            print(f"JÁ CRIADO: {fake_id}")
            return cls._cache[fake_id]

        instance = super().__new__(cls)
        cls._cache[fake_id] = instance
        return instance

    def __init__(self, street: str, number: int) -> None:
        if not hasattr(self, "_initialized"):
            super().__init__(street, number)
            print(f"INICIALIZADO: {self}")
            self._initialized = True


type Addresses = dict[int, Address]  # 3 / usando TypeAlias para criar um tipo


@dataclass
class Person:  # 1
    name: str
    age: int
    _addresses: Addresses = field(
        default_factory=dict[int, Address],
        init=False,  # não é obrigatório inicializa-lo na instância
        repr=False,  # não aparece no __repr__
    )  # 2/3

    _new_address_index = 0

    def add_address(self, *addresses: Address) -> None:
        for address in addresses:
            self._addresses[self._new_address_index] = address
            self._new_address_index += 1

    def get_address(self, index: int) -> Address | None:
        return self._addresses.get(index, None)


if __name__ == "__main__":
    p1 = Person("Walter", 22)
    print(p1)

    a1 = Address("rua das Romãs", 28)
    a2 = Address("rua Framboesa", 56)

    c1 = CacheAddress("cached 1", 1)
    c2 = CacheAddress("cached 2", 2)
    c3 = CacheAddress("cached 3", 3)
    c31 = CacheAddress("cached 1", 1)

    p1.add_address(a1, a2, c1, c2, c3)
    print(p1.get_address(0))
    print(p1.get_address(1))
    print(p1.get_address(2))
    print(p1.get_address(3))
    print(p1.get_address(4))
