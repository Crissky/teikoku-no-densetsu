from dataclasses import dataclass
from typing import TYPE_CHECKING, Tuple, Type, Union

from teikoku.enum.stats import BaseStatsEnum, BasicStatsEnum
from teikoku.stats.base import BaseStats

if TYPE_CHECKING:
    from teikoku.entity.world.world_entity import WorldEntity


@dataclass
class BasicStats(BaseStats):
    _entity: "WorldEntity"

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

    # TODO adicionar _set_stats()

    @property
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """

        return "basic_"

    @property
    def entity(self) -> "WorldEntity":
        """Entidade que contém as estatíticas base."""

        return self._entity

    @property
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        return (BasicStatsEnum,)
