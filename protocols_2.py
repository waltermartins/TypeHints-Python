# composição de protocolos em python: do ISP à tipagem strutural
# podemos compor protocolos como "blocos de Lego", ou seja, é possivel criar
# varios protocolos pequenos com comportamento unico e depois unir esses
# protocolos em algo maior. Este é um caso interessante para aderir ao
# Interface Segregation Principle (ISP) do SOLID.

import json
from collections.abc import Callable
from pathlib import Path
from typing import Protocol


class SupportsRead[Out](Protocol):
    def read(self) -> Out: ...


class SupportsWrite[In](Protocol):
    def write(self, data: In) -> None: ...


class SupportsReadWrite[In, Out](SupportsWrite[In], SupportsRead[Out], Protocol): ...


class FileDataManager[Out](SupportsReadWrite[str, Out]):
    def __init__(self, path: Path, parser: Callable[[str], Out]) -> None:
        self.path = Path
        self.parser = parser

    def read(self) -> Out:
        with open("self.path", encoding="utf-8") as file:
            data = file.read()

        return self.parser(data)

    def write(self, data: str) -> None:
        with open("self.path", "w", encoding="utf-8") as file:
            file.write(data)


def manage_file[Out](file_manager: SupportsReadWrite[str, Out], data: str) -> Out:
    file_manager.write(data)
    return file_manager.read()


if __name__ == "__main__":
    # parser Json para List[int]
    file_manager = FileDataManager[list[int]](Path("./exemplo.txt"), json.loads)

    print(file_manager, type(file_manager))

    data = manage_file(file_manager, "[1,2,3,4]")

    print(data, type(data))

    # parser Json para dict[str, int]
    file_manager = FileDataManager[dict[str, int]](Path(".exemplo2.txt"), json.loads)
    data = manage_file(file_manager, '{"a": 1, "b": 2}')
    print(data, type(data))

# proxima aula 12
