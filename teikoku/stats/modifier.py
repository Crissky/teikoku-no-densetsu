from dataclasses import dataclass, field
from enum import Enum
from typing import Union

from repository.mongo.base import MongoBase

MAX_VALUE = 999_999
MIN_VALUE = -999_999


@dataclass(frozen=True)
class ModifierStats(MongoBase):
    strength: int
    dexterity: int
    vitality: int
    intelligence: int
    spirit: int
    faith: int
    hp: int
    physical_attack: int
    physical_defense: int
    magical_attack: int
    magical_defense: int
    speed: int
    luck: int

    def __post_init__(self):
        dataclass_fields = self.__dataclass_fields__
        error_list = []

        for name in self.init_field_names:
            metadata = dataclass_fields[name].metadata
            value = getattr(self, name)
            min_value = metadata.get("min")
            max_value = metadata.get("max")
            if (
                isinstance(min_value, (int, float))
                and isinstance(max_value, (int, float))
                and value < min_value
                and value > max_value
            ):
                error_list.append(
                    f"{name} precisa estar entre {min_value} e {max_value}. "
                    f"Valor: {value}."
                )
        if error_list:
            raise ValueError("\n".join(error_list))

    def __getitem__(self, name: Union[Enum, str]):
        if isinstance(name, Enum):
            name = name.value
        if not isinstance(name, str):
            raise TypeError(
                "name precisa ser uma str ou um Enum. "
                f"Tipo: {type(name).__name__}"
            )
        return getattr(self, name)


class SumModifierStats(ModifierStats):
    strength: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    dexterity: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    vitality: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    intelligence: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    spirit: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    faith: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    hp: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    physical_attack: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    physical_defense: int = field(
        metadata={"min": MIN_VALUE, "max": MAX_VALUE}
    )
    magical_attack: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    magical_defense: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    speed: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})
    luck: int = field(metadata={"min": MIN_VALUE, "max": MAX_VALUE})


class MultplierModifierStats(ModifierStats):
    strength: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    dexterity: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    vitality: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    intelligence: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    spirit: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    faith: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    hp: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    physical_attack: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    physical_defense: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    magical_attack: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    magical_defense: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    speed: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
    luck: float = field(metadata={"min": 1.0, "max": MAX_VALUE})
