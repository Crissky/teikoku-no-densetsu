from abc import abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional, Tuple, Type, Union

from repository.mongo.base import MongoBase
from teikoku.enum.stats import GenericStatsEnum
from teikoku.util._enum import try_enum

if TYPE_CHECKING:
    from teikoku.entity.world.world_entity import WorldEntity


@dataclass
class GenericStats(MongoBase):
    _entity: "WorldEntity"

    UPDATABLE_ATTR_LIST = ()

    def __getitem__(self, key: Union[GenericStatsEnum, str]) -> Any:
        key = self.get_enum_stats(key)
        if isinstance(key, self.enum_stats):
            return self._get_stats(self, attr_enum=key)
        else:
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

    def __setitem__(self, key: Union[GenericStatsEnum, str], value: Any):
        key = self.get_enum_stats(key)
        if isinstance(key, self.enum_stats):
            return self._set_stats(attr_enum=key, value=value)
        else:
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

    def get_enum_stats(self, name: str) -> Optional[GenericStatsEnum]:
        """Transforma a str em um dos GenericStatsEnum de self.enum_stats."""

        if isinstance(name, str):
            for enum_class in self.enum_stats:
                enum_stats = try_enum(name=name, enum_class=enum_class)
                if isinstance(enum_stats, enum_class):
                    return enum_stats
        else:
            raise TypeError(
                f"name precisa ser uma uma str ou do tipo {self.enum_stats}. "
                f"Tipo: {type(name).__name__}."
            )

    def get_prefixed_key(self, key: Union[GenericStatsEnum, str]) -> str:
        """Retorna o self.prefix concatenado ao value de GenericStatsEnum.

        Levanta uma excessão caso o name não corresponda a algum dos membros
        do GenericStatsEnum de self.enum_stats.
        """

        key = self.get_enum_stats(key)
        if not isinstance(key, self.enum_stats):
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

        return self.prefix + key.value

    @property
    def entity(self) -> "WorldEntity":
        """Entidade que contém as estatíticas base."""

        return self._entity

    @property
    def enum_stats(self) -> Tuple[Type[GenericStatsEnum]]:
        return (GenericStatsEnum,)

    @property
    def telegram_text(self) -> str:
        text = "\n".join(
            f"*{member.name.title()}*: {self[member]}"
            for enum in self.enum_stats
            for member in enum
        )

        return text

    @abstractmethod
    def _get_stats(self, attr_enum: GenericStatsEnum) -> Union[int, float]:
        """Função que calcula as estatíticas no getitem."""

    @abstractmethod
    def _set_stats(self, attr_enum: GenericStatsEnum, value: Any):
        """Função que define as estatíticas no setitem."""

    @property
    @abstractmethod
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """
