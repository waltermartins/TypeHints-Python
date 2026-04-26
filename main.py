# primitivos

from typing import Final

nome: str = "walter"
valor: int = 123
value: float = 3.5
number: complex = 3 + 4j
is_valid: bool = True
data: bytes = b"whatever"

CONSTANTE = "um valor constante"
CONSTANTE_DOIS: Final[list[str]] = ["a", "b", "c"]
constante_tres: Final[dict[str, int]] = {"valor": 90}

# Coleções

lista: list[int] = [1, 2, 3, 4]
tupla_dois_valores: tuple[str, int] = ("valor", 150)
tupla_varios_valores: tuple[str, ...] = ("valor", "outro valor qualquer")
conjunto: set[int] = {1, 2, 3, 4}
conjunto_imutavel: frozenset[int] = frozenset([1, 2, 3, 4])
dicionario: dict[str, int] = {"chave": 234, "key": 340}
numeros: range = range(10)
nada: None = None  # representa ausencia de valores
qualquer_coisa: object = "qualquer valor"
tipo_meu: type[str] = str  # utilizado para definir o tipo como seu objeto

# Tipando funções


def remove_duplicates(items: list[str]) -> list[str]:
    to_dict = dict.fromkeys(items)
    return list(to_dict)


list_with_duplicates = ["walter", "a", "b", "c", "a", "walter", "c"]
unique_items = remove_duplicates(list_with_duplicates)
print(unique_items)


# CALLABLE
from collections.abc import Callable  # noqa: E402


def with_callback(x: float, y: float, callback: Callable[[str], None]) -> float:
    result = x + y
    callback(f"O resultado é {result = }")
    return result


res = with_callback(10, 12, print)


def with_args(*args: str) -> None:
    print(*args)


def with_kwargs(*args: int, **kwargs: str) -> None:
    print("Args:", *args)
    print("kwargs:", kwargs)


# CLASSES
# classes são tipos de objetos


class Animal:
    def __init__(self, name: str) -> None:
        self.name: str = name


def get_animal_name(animal: Animal) -> None:  # o argumento é do tipo da classe
    print(f"Classe: {type(animal).__name__}")
    print(f"{animal.name = !r}")


dog = Animal("Rolf")
get_animal_name(dog)
