# Protocol e structural subtyping: tipagem estática no python
# tipagem nominal e tipagem estrutural
# até agora vimos a tipagem nominal, ou seja, uma classe só é subtipo de outra
# se você declarar isso explicitamente.
# o python é famoso pelo duck typing: "se anda como um pato e faz quack como
# um pato, eu trato como um pato", ou seja,no runtime o python naõ tá checando
# herança, mas sim, se determinado método ou atributo existe no objeto.
# na tipagem estática tambem temos um equivalente a esse duck typing, e isso
# se chama tipagem estrutural (structural typing)
# para trabalhar com tipagem estrutural, usamos 'Protocol', ele permite que a
# gente defina um "contrato" de metodos/atributos que qualquer classe pode
# cumprir, mesmo sem declarar herança.

from dataclasses import dataclass
from typing import Protocol


# estipula um contrato que as classes terão que seguir
class SupportTalk(Protocol):
    name: str

    def talk(self, phrase: str) -> None: ...


@dataclass
class Person:
    name: str

    def talk(self, phrase: str) -> None:
        print(phrase)


@dataclass
class Toy:
    # model: str type ignore
    name: str

    def talk(self, phrase: str) -> None:
        print(phrase)


def talk(obj: SupportTalk, phrase: str) -> None:
    print(f"{obj.__class__.__name__}({obj.name}) will talk")
    obj.talk(phrase)


if __name__ == "__main__":
    person1 = Person("Walter")
    toy1 = Toy("Samsung")

    talk(person1, "I know how to talk")
    talk(toy1, "I know how to talk")

# todos os princípios do SOLID


class SupportsRead(Protocol):
    path: str

    def read(self) -> object: ...


class JsonManager:
    def __init__(self, path: str) -> None:
        self.path = path

    def read(self) -> dict[str, object]: ...


class CsvManager:
    def __init__(self, path: str) -> None:
        self.path = path

    def read(self) -> str: ...


def load_data(reader: SupportsRead) -> object:
    # reader com JsonManager ou CsvManager, seria depender de algo concreto
    # usando Protocol estamos dependendo de uma abstração
    # isso é chamado de: Dependecy Inversion Principle
    # O protocolo SupportsRead só tem o método que ele precisa ter
    # esse principio é chamada de Interface Segregation Principle
    # aqui temos também substituição: Liskov Substitution Principle
    # Talvez não precisemos mais tocar no codigo dessa função
    # portanto Open Closed Principle
    # essa função só tem um unico motivo para mudar, SupportsRead.
    # chamamos isso de Single Responsibility Principle:
    return reader.read()


if __name__ == "__main__":
    json_data = load_data(JsonManager("file.json"))
    csv_data = load_data(CsvManager("file.csv"))


# ABC -> contrato nominal com efeito em runtime. você precisa herdar de ABC
# classes que não implementam os abstratos não instanciam.
# Protocols -> Contrato estrutural pensado pro type checker. você não precisa
# herdar, basta ter a forma certa (metodos/atributos). ele verifica se o
# atributo existe, não a se assinatura bate 100%.

# regrinha:
# precisa impor regra em runtime via herança? -> ABC
# quer aceitar quem tem a forma certa sem acoplamento nominal? -> Protocols
