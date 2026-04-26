# classes genericas e TypeVar
# A tipagem de classes genericas ou Generic Classes seguem o mesmo padrão das
# funções genéricas. Defina um type parameter na classe e automaticamente ela
# se tornará uma classe generica com a nova sintaxe de PEP 605.

# No exemplo abaixo temos um MutableMapping que está fixado com chave e valor
# Nosso trabalho é tornar esse mapping em uma classe generica que aceite
# parametros de tipo (type parameter) para que ela possa ser usada com os tipos
# que cumprem o objetivo.
# O objetivo final é ter a possibilidade de inverter chave e valor
# a chave precisa ser hashable (imutavel)

from _collections_abc import Iterable, Iterator, Mapping, MutableMapping


class MyMutableDict[k, v](MutableMapping[k, v]):
    def __init__(self, data: Mapping[k, v] | Iterable[tuple[k, v]]) -> None:
        self._data: dict[k, v] = dict(data)

    def inv(self) -> MutableMapping[v, k]:
        inverted = ((v, k) for k, v in self._data.items())
        return MyMutableDict(data=inverted)

    def inv_strict(self) -> MutableMapping[v, k]:
        inverted: MutableMapping[v, k] = {}
        for k, v in self._data.items():
            if v in inverted:
                msg = f"Key={v!r} is not allowed because {v!r} is a key duplication"
                raise ValueError(msg)
            inverted[v] = k
        return MyMutableDict(data=inverted)

    def __iter__(self) -> Iterator[k]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __getitem__(self, key: k) -> v:
        return self._data[key]

    def __setitem__(self, key: k, value: v) -> None:
        self._data[key] = value

    def __delitem__(self, key: k) -> None:
        del self._data[key]

    def __repr__(self) -> str:
        attrs = [f"{k}={v!r}" for k, v in self._data.items()]
        cls_name = type(self).__name__
        return f"{cls_name}({', '.join(attrs)})"


if __name__ == "__main__":
    data1 = ("chave1", 1), (2, "chave2")

    data2 = (1, "chave1"), (2, "chave2")
    data3 = (1, (1, 2, 3)), (2, [4, 5, 6])

    my_dict1 = MyMutableDict(data=data1)
    my_dict2 = MyMutableDict(data=data2)
    my_dict3 = MyMutableDict(data=data3)

    print(my_dict1)
