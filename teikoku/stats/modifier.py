from dataclasses import dataclass, field
from enum import Enum
from typing import Union

from repository.mongo.base import MongoBase

DEFAULT_SUM_VALUE = 0
MAX_SUM_VALUE = 9_999
MIN_SUM_VALUE = -9_999
DEFAULT_MULT_VALUE = 1.0
MAX_MULT_VALUE = 5.0
MIN_MULT_VALUE = 1.0


@dataclass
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

    UPDATABLE_ATTR_LIST = ()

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
@dataclass
class SumModifierStats(ModifierStats):
    strength: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    dexterity: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    vitality: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    intelligence: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    spirit: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    faith: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    hp: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    physical_attack: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    physical_defense: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    magical_attack: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    magical_defense: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    speed: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )
    luck: int = field(
        default=DEFAULT_SUM_VALUE,
        metadata={"min": MIN_SUM_VALUE, "max": MAX_SUM_VALUE},
    )

    UPDATABLE_ATTR_LIST = ()
@dataclass
class MultplierModifierStats(ModifierStats):
    strength: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    dexterity: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    vitality: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    intelligence: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    spirit: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    faith: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    hp: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    physical_attack: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    physical_defense: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    magical_attack: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    magical_defense: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    speed: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )
    luck: float = field(
        default=DEFAULT_MULT_VALUE,
        metadata={"min": MIN_MULT_VALUE, "max": MAX_MULT_VALUE},
    )

    UPDATABLE_ATTR_LIST = ()

