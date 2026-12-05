from enum import Enum
from typing import Optional, Type, Union


def try_enum(name: str, enum_class: Union[Enum, Type[Enum]]) -> Optional[Enum]:
    """Tenta converter um valor em um Enum. Se não conseguir, retorna None."""

    if isinstance(enum_class, Enum):
        enum_class = enum_class.__class__

    if not isinstance(enum_class, type):
        raise TypeError(
            "enum_class deve ser uma classe Enum e não uma instância de "
            f"{type(enum_class).__name__}."
        )
    if not issubclass(enum_class, Enum):
        raise TypeError(
            f"enum_class deve uma classe Enum e não a classe "
            f"{enum_class.__name__}."
        )
    if not isinstance(name, str):
        name_type_name = type(name).__name__
        raise TypeError(f"value deve ser do tipo str. Tipo: {name_type_name}.")

    try:
        return enum_class(name)
    except ValueError:
        return enum_class.__members__.get(name)


def try_enums(name: str, *enum_classes: Type[Enum]) -> Optional[Enum]:
    for enum_class in enum_classes:
        enum_member = try_enum(name=name, enum_class=enum_class)
        if isinstance(enum_member, enum_class):
            return enum_member


if __name__ == "__main__":

    class TestEnum(Enum):
        A = "a"
        B = "b"
        C = "c"
        D = "d"

    print(" START LOCAL TEST ".center(79, "="))

    print("STRING NAME", try_enum("A", TestEnum))
    print("STRING VALUE", try_enum("b", TestEnum))
    print("STRING NAME AND INSTANCE", try_enum("C", TestEnum.A))
    print("STRING VALUE AND INSTANCE", try_enum("d", TestEnum.A))
    print("STRING INVALID", try_enum("e", TestEnum))
    print("STRING INVALID AND INSTANCE", try_enum("F", TestEnum.A))

    print(" END LOCAL TEST ".center(79, "="))
