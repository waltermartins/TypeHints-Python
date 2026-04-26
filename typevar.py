# TypeVar e funções genericas no python
# Type variable (TypeVar) é  um parametro de tipo que atua como símbolo
# para um tipo ainda nao conhecido. Seu valor será substituído por um tipo
# concreto durante a verificação estática ou inferencia de tipos.

# definições:
class Person[T]: ...  # O 'T' significa "type parameter" ou "type variable"


# Person[str]("John")

from collections.abc import Hashable, Iterable, MutableMapping, Sequence


# O "T" define que teremos valores com tipos genericos dentro da função
def filter_by_type[T](items: Iterable[object], values: type[T]) -> list[T]:
    return [item for item in items if isinstance(item, values)]
    # for item in items:
    #   if isinstance(item, values):
    #       list_items.append(item)


def reverse_in_groups[T](items: Sequence[T], group_size: int = 2) -> list[T]:
    return [
        group
        for index in range(0, len(items), group_size)
        for group in reversed(items[index : index + group_size])
    ]


def invert_mapping[K, V: Hashable](m: MutableMapping[K, V]) -> MutableMapping[V, K]:
    return {value: key for key, value in m.items()}


if __name__ == "__main__":
    mixed = [1, 2, 3, "a", "b", {10, 20}]
    filtered = filter_by_type(mixed, str)
    print(filtered)

    reversed_groups = reverse_in_groups(mixed)
    print(reversed_groups)

    dict1 = {"a": 1, "b": 2, "c": 3}
    reverted = invert_mapping(dict1)
    revert = invert_mapping(reverted)
    print(reverted)
    print(revert)

    # U = TypeVar("U", bound=str) só pode ser sub stituido por str ou subtipos
    # U = YperVar("U", covariant=True) permite que subtipos sejam aceitos onde
    # se espera o tipo base
    # U = TypeVar("U", contravariant=True) permite que supertipos sejam aceitos
    # onde se espera o subtipo
    # U = TypeVar("U", bound=str | bytes) aceita apenas ambos ou seus subtipos

    # proxima 09
