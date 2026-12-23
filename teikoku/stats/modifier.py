from dataclasses import dataclass, field, fields
from enum import Enum
from typing import Tuple, Type, Union

from teikoku.enum.stats import GenericStatsEnum, BasicStatsEnum, CombatStatsEnum
from teikoku.stats.generic import GenericStats
from teikoku.util._enum import try_enum

DEFAULT_SUM_VALUE = 0
MAX_SUM_VALUE = 9_999
MIN_SUM_VALUE = -9_999
DEFAULT_MULT_VALUE = 0.0
MAX_MULT_VALUE = 5.0
MIN_MULT_VALUE = 0.0


@dataclass
class ModifierStats(GenericStats):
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
            is_name_stats = self.is_name_stats(name)
            min_value = metadata.get("min")
            max_value = metadata.get("max")

            if (
                is_name_stats
                and isinstance(min_value, (int, float))
                and isinstance(max_value, (int, float))
                and (value < min_value or value > max_value)
            ):
                error_list.append(
                    f"{name} precisa estar entre {min_value} e {max_value}. "
                    f"({name}={value})."
                )
            elif is_name_stats and (
                not isinstance(min_value, (int, float))
                or not isinstance(max_value, (int, float))
            ):
                error_list.append(
                    f"{name} é um stats e possui o min ou o max não numérico. "
                    f"(min={min_value}, max={max_value})."
                )

        if error_list:
            raise ValueError("\n".join(error_list))

    def __getitem__(self, key: Union[Enum, str]):
        if isinstance(key, Enum):
            key = key.value
        if not isinstance(key, str):
            raise TypeError(
                "name precisa ser uma str ou um Enum. "
                f"Tipo: {type(key).__name__}"
            )
        return getattr(self, key)

    def is_name_stats(self, name: str) -> bool:
        """Retorna True se name for um dos nomes das estatísticas."""

        if isinstance(name, str):
            for enum_class in self.enum_stats:
                temp_name = try_enum(name=name, enum_class=enum_class)
                if isinstance(temp_name, enum_class):
                    name = temp_name
                    break
        else:
            return False

        return isinstance(name, self.enum_stats)

    @property
    def enum_stats(self) -> Tuple[Type[GenericStatsEnum]]:
        return (BasicStatsEnum, CombatStatsEnum)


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

    @property
    def telegram_text(self) -> str:
        text = "\n".join(
            f"*{f.name.title()}*: {self[f.name]}"
            for f in fields(self)
            if self.is_name_stats(f.name)
            and isinstance(self[f.name], int)
            and self[f.name] != DEFAULT_SUM_VALUE
        )

        return text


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

    @property
    def telegram_text(self) -> str:
        text = "\n".join(
            f"*{f.name.title()}*: {self[f.name]}"
            for f in fields(self)
            if self.is_name_stats(f.name)
            and isinstance(self[f.name], float)
            and self[f.name] != DEFAULT_MULT_VALUE
        )

        return text


if __name__ == "__main__":
    print(" START LOCAL TEST ".center(79, "="))

    sms = SumModifierStats(strength=-10)
    print("\nSUM MODIFIER STATS ".ljust(79, "="))
    print("STRING:", sms)
    print("REPR:", sms.__repr__())
    print("TO_DICT:", sms.to_dict())
    print("TELEGRAM_TEXT:", sms.telegram_text)
    print("GET ITEM STRENGTH:", sms[BasicStatsEnum.STRENGTH])
    print("GET ITEM PHYSICAL_ATTACK:", sms["physical_attack"])

    mms = MultplierModifierStats(physical_attack=10, magical_defense=-10)
    print("\nMULT MODIFIER STATS ".ljust(79, "="))
    print("STRING:", mms)
    print("REPR:", mms.__repr__())
    print("TO_DICT:", mms.to_dict())
    print("TELEGRAM_TEXT:", mms.telegram_text)
    print("GET ITEM STRENGTH:", mms[BasicStatsEnum.STRENGTH])
    print("GET ITEM PHYSICAL_ATTACK:", mms["physical_attack"])

    print(" END LOCAL TEST ".center(79, "="))
