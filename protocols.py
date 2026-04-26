from collections.abc import Callable

# Covariância - hierarquia caminha para frente
type C[T] = tuple[T, ...]

integers: C[int] = 1, 0, 1, 0
boleans: C[bool] = True, False, True, False

# boleans = integers  / bool é um subtipo de int. A hierarquia não anda pra trás

integers = boleans  # como bool é um subtipo de int, posso atribui-lo aos inteiros


# Contravariância - a hierarquia caminha para trás


class Animal: ...


class Dog(Animal): ...


class Pitbull(Dog): ...


# Pitbull <: Dog <: Animal / Pitbull é um subtipo de Dog que é um subtipo de Animal
# um especialista em Animal cuida de Dog que cuida de Pitbull


# funções especializadas em lidar com os tipos
def handle_pitbull(pitbull: Pitbull) -> None: ...
def handle_dog(dog: Dog) -> None: ...
def handle_animal(animal: Animal) -> None: ...


def handler(handler: Callable[[Dog], None]) -> None: ...


handler(handle_dog)
handler(handle_animal)
# handler(handle_pitbull) / um especialista em pitbuul não pode cuidar de Dog


# Invariância - os tipo precisam ser iguais


def handle_str_int(items: list[str | int]) -> None: ...


# my_list: list[str] = ["a", "b", "c"] # noqa
my_list: list[str | int] = ["a", "b", "c"]

handle_str_int(my_list)  # o tipo precisa ser igual ao do argumento
