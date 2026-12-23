from dataclasses import dataclass, field
from typing import List, Union

from repository.mongo.base import MongoBase
from teikoku.enum.stats import GenericStatsEnum
from teikoku.stats.modifier import (
    DEFAULT_MULT_VALUE,
    DEFAULT_SUM_VALUE,
    MAX_MULT_VALUE,
    MAX_SUM_VALUE,
    MIN_MULT_VALUE,
    MIN_SUM_VALUE,
    ModifierStats,
    MultplierModifierStats,
    SumModifierStats,
)


@dataclass
class ModifierStatsList(MongoBase):
    _list: List[ModifierStats] = field(default_factory=list)

    UPDATABLE_ATTR_LIST = ()

    def add(self, modifier: ModifierStats):
        if isinstance(modifier, ModifierStats):
            self._list.append(modifier)
        else:
            raise TypeError(
                "modifier precisa ser uma instância de ModifierStats. "
                f"Tipo: {type(modifier).__name__}"
            )

    def get_attr_sum(self, name: Union[GenericStatsEnum, str]) -> int:
        sum_modifier = DEFAULT_SUM_VALUE
        for modifier in self._list:
            if isinstance(modifier, SumModifierStats):
                sum_modifier += modifier[name]

        return max(min(sum_modifier, MAX_SUM_VALUE), MIN_SUM_VALUE)

    def get_attr_mult(self, name: Union[GenericStatsEnum, str]) -> float:
        mult_modifier = DEFAULT_MULT_VALUE
        for modifier in self._list:
            if isinstance(modifier, MultplierModifierStats):
                mult_modifier += modifier[name]

        return max(min(mult_modifier, MAX_MULT_VALUE), MIN_MULT_VALUE)

    @property
    def telegram_text(self) -> str:
        if self._list:
            enum_stats = self._list[0].enum_stats
            sum_text = "\n".join(
                f"*{member.name.title()}*: {self.get_attr_sum(member)}"
                for enum in enum_stats
                for member in enum
                if member.is_modifiable_stats
                and self.get_attr_sum(member) != DEFAULT_SUM_VALUE
            )
            mult_text = "\n".join(
                f"*{member.name.title()}*: {self.get_attr_mult(member)}"
                for enum in enum_stats
                for member in enum
                if member.is_modifiable_stats
                and self.get_attr_mult(member) != DEFAULT_MULT_VALUE
            )
            return f"SOMADORES:\n{sum_text}\n\nMULTIPLICADORES\n{mult_text}"
        else:
            return "Não há modificadores."


if __name__ == "__main__":
    print(" START LOCAL TEST ".center(79, "="))

    _list = [
        SumModifierStats(strength=-10),
        SumModifierStats(strength=10),
        SumModifierStats(strength=10),
        SumModifierStats(strength=10),
        SumModifierStats(vitality=MIN_SUM_VALUE),
        SumModifierStats(vitality=MIN_SUM_VALUE),
        SumModifierStats(dexterity=MAX_SUM_VALUE),
        SumModifierStats(strength=10, dexterity=MAX_SUM_VALUE),
        MultplierModifierStats(physical_attack=0.5, magical_defense=2),
        MultplierModifierStats(physical_attack=0.5, magical_defense=2),
        MultplierModifierStats(physical_attack=0.5, magical_defense=2),
    ]
    ms_list = ModifierStatsList(_list=_list)
    print("MODIFIER LIST:", ms_list.telegram_text)

    print(" END LOCAL TEST ".center(79, "="))
