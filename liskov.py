# Principio da substituição de Liskov
# pré-condições - O subtipo não pode ser mais restritivo que o tipo base
# pós-condições - O subtipo não pode enfraquecer as condições do tipo base
# invariantes - O subtipo deve manter todos os invariantes do tipo base

# Podemos apenas ser mais abrangentes nos parametros e mais restritivos nos retornos

from collections.abc import Sequence
from typing import override


class Base:
    def execute(self, param: Sequence[int]) -> Sequence[int]: ...


class Subtipo(Base):
    @override
    def execute(self, param: Sequence[int]) -> Sequence[int]: ...

    # o parametro Sequence pode ser mais generico que o tipo base
    # o tipo do parametro Sequence não pode ser mais restritivo do tipo base
    # o tipo do retorno pode ser mais restritivo


# proxima 8
