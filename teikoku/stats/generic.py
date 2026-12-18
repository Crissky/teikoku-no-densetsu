from abc import abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional, Tuple, Type, Union

from repository.mongo.base import MongoBase
from teikoku.enum.stats import BaseStatsEnum
from teikoku.util._enum import try_enum

if TYPE_CHECKING:
    from teikoku.entity.world.world_entity import WorldEntity


@dataclass
class GenericStats(MongoBase):
    _entity: "WorldEntity"

    UPDATABLE_ATTR_LIST = ()

    def get_enum_stats(self, name: str) -> Optional[BaseStatsEnum]:
        """Transforma a str em um dos BaseStatsEnum de self.enum_stats."""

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

    def get_prefixed_key(self, key: Union[BaseStatsEnum, str]) -> str:
        """Retorna o self.prefix concatenado ao value de BaseStatsEnum.

        Levanta uma excessão caso o name não corresponda a algum dos membros
        do BaseStatsEnum de self.enum_stats.
        """

        key = self.get_enum_stats(key)
        if not isinstance(key, self.enum_stats):
            raise TypeError(
                f"key precisa ser uma str válida com o value ou name de "
                f"{self.enum_stats} ou um membro desse(s) enum(s). "
                f"Tipo: {type(key).__name__}"
            )

        return self.prefix + key.value

    @abstractmethod
    def _get_stats(self, attr_enum: BaseStatsEnum) -> Union[int, float]:
        """Função que calcula as estatíticas no getitem."""

    @abstractmethod
    def _set_stats(self, attr_enum: BaseStatsEnum, value: Any):
        """Função que define as estatíticas no setitem."""

    @abstractmethod
    def __getitem__(self, key: Union[BaseStatsEnum, str]) -> Any:
        """Retorna o valor da estatística correspondente ao key."""

    @abstractmethod
    def __setitem__(self, key: Union[BaseStatsEnum, str], value: Any):
        """Define o valor da estatística correspondente ao key."""

    @property
    @abstractmethod
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        """Retorna uma tupla com as classes de enums que são usadas para o
        getitem e setitem desse objeto.
        """

    @property
    @abstractmethod
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """

    @property
    def entity(self) -> "WorldEntity":
        """Entidade que contém as estatíticas base."""

        return self._entity
