from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Tuple, Type, Union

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
            ...
            # TODO: Implementar cálculo de stats modificáveis.

    @property
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """

        return "basic_"

    @property
    def entity(self) -> Any:
        """Entidade que contém as estatíticas base."""

        return self._entity

    @property
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        return (BasicStatsEnum,)
