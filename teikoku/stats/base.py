from abc import abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional, Tuple, Type, Union

from teikoku.enum.stats import BaseStatsEnum
from teikoku.stats.generic import GenericStats
from teikoku.util._enum import try_enum

if TYPE_CHECKING:
    from teikoku.entity.world.world_entity import WorldEntity


@dataclass
class BaseStats(GenericStats):
    UPDATABLE_ATTR_LIST = ()

    def __getitem__(self, key: Union[BaseStatsEnum, str]) -> Any:
        key = self.get_enum_stats(key)
        if isinstance(key, self.enum_stats):
            return self._get_stats(self, attr_enum=key)
        else:
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

    def __setitem__(self, key: Union[BaseStatsEnum, str], value: Any):
        key = self.get_enum_stats(key)
        if isinstance(key, self.enum_stats):
            return self._set_stats(attr_enum=key, value=value)
        else:
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

    @property
    @abstractmethod
    def entity(self) -> "WorldEntity":
        """Entidade que contém as estatíticas base."""

    @property
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        return (BaseStatsEnum,)

    @property
    def telegram_text(self) -> str:
        text = "\n".join(
            f"*{member.name.title()}*: {self[member]}"
            for enum in self.enum_stats
            for member in enum
        )

        return text
