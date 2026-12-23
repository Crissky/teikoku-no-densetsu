from dataclasses import dataclass
from typing import Tuple, Type, Union

from teikoku.enum.stats import GenericStatsEnum, BasicStatsEnum
from teikoku.stats.generic import GenericStats

MIN_BASE_STAT_VALUE = 1


@dataclass
class BasicStats(GenericStats):
    UPDATABLE_ATTR_LIST = ()

    def _get_stats(self, attr_name: BasicStatsEnum) -> Union[int, float]:
        if not isinstance(attr_name, self.enum_stats):
            raise TypeError(
                f"attr_name precisa ser do tipo {self.enum_stats}. "
                f"Tipo: {type(attr_name).__name__}."
            )
        elif attr_name == BasicStatsEnum.LEVEL:
            prefixed_name = self.get_prefixed_key(attr_name)
            return getattr(self.entity, prefixed_name)
        elif attr_name.is_modifiable_stats:
            prefixed_name = self.get_prefixed_key(attr_name)
            sm_list = self.entity.stat_modifier_list
            base_value = getattr(self.entity, prefixed_name)
            sum_value = sm_list.get_attr_sum(name=prefixed_name)
            mult_value = sm_list.get_attr_mult(name=prefixed_name)

            return sum_value + (base_value * mult_value)

    def _set_stats(self, attr_name: BasicStatsEnum, value: int):
        if not isinstance(attr_name, self.enum_stats):
            raise TypeError(
                f"attr_name precisa ser do tipo {self.enum_stats}. "
                f"Tipo: {type(attr_name).__name__}."
            )
        elif not isinstance(value, int):
            raise TypeError(
                "O value precisa ser do tipo int. Tipo: "
                f"{type(value).__name__}."
            )
        elif value < MIN_BASE_STAT_VALUE:
            raise ValueError(
                "O value precisa ser maior ou igual a "
                f"{MIN_BASE_STAT_VALUE}. Valor: {value}."
            )
        else:
            prefixed_name = self.get_prefixed_key(attr_name)
            return setattr(self.entity, prefixed_name, value)

    @property
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """

        return "basic_"

    @property
    def enum_stats(self) -> Tuple[Type[GenericStatsEnum]]:
        return (BasicStatsEnum,)


if __name__ == "__main__":
    from itertools import chain

    from teikoku.enum.stats import CombatStatsEnum

    print(" START LOCAL TEST ".center(79, "="))
    entity = (
        {
            (
                f"basic_{e.value}"
                if e != BasicStatsEnum.LEVEL
                else f"{e.value}"
            ): (10 if e != BasicStatsEnum.LEVEL else 1)
            for e in chain(BasicStatsEnum, CombatStatsEnum)
        },
    )
    bss = BasicStats(_entity=entity)
    print(bss)
    print(" END LOCAL TEST ".center(79, "="))
