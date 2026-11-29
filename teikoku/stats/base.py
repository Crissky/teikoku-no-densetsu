from abc import abstractmethod
from dataclasses import dataclass
from typing import Any, Optional, Tuple, Type, Union

from repository.mongo.base import MongoBase
from teikoku.enum.stats import BaseStatsEnum
from teikoku.util._enum import try_enum


@dataclass
class BaseStats(MongoBase):

    def __getitem__(self, name: Union[BaseStatsEnum, str]) -> Any:
        name = self.get_enum_stats(name)
        if isinstance(name, str) and name in self.init_field_names:
            return getattr(self, name)
        elif isinstance(name, self.enum_stats):
            return self._calculate_stats(self, name)
        else:
            raise TypeError(
                f"name precisa ser uma str ou do tipo {self.enum_stats}. "
                f"Tipo: {type(name).__name__}"
            )

    def __setitem__(self, name: Union[BaseStatsEnum, str], value):
        name = self.get_enum_stats(name)
        if isinstance(name, str) and name in self.init_field_names:
            return setattr(self, name, value)
        elif isinstance(name, self.enum_stats):
            prefixed_name = self.get_prefixed_name(name)
            return setattr(self.entity, prefixed_name, value)
        else:
            raise TypeError(f"{name} não é um atributo 'setável'.")

    def get_enum_stats(self, name: str) -> Optional[BaseStatsEnum]:
        """Transforma a str em um dos BaseStatsEnum de self.enum_stats."""

        if isinstance(name, str):
            for enum_class in self.enum_stats:
                temp_name = try_enum(name=name, enum_class=enum_class)
                if isinstance(temp_name, enum_class):
                    name = temp_name
                    break
        else:
            raise TypeError(
                f"name precisa ser uma uma str ou do tipo {self.enum_stats}. "
                f"Tipo: {type(name).__name__}."
            )

    def get_prefixed_name(self, name: Union[BaseStatsEnum, str]) -> str:
        """Retorna o self.prefix concatenado ao value de BaseStatsEnum.

        Levanta uma excessão caso o name não corresponda a algum dos membros
        do BaseStatsEnum de self.enum_stats.
        """

        name = self.get_enum_stats(name)
        if not isinstance(name, self.enum_stats):
            raise TypeError(
                f"name precisa ser do tipo {self.enum_stats} ou uma string "
                "equivalente ao name ou values desse tipo. "
                f"Tipo: {type(name).__name__}."
            )

        return self.prefix + name.value

    @abstractmethod
    def _calculate_stats(self, attr_name: BaseStatsEnum) -> Union[int, float]:
        """Função que calcula as estatíticas no getitem."""

    @property
    @abstractmethod
    def prefix(self) -> str:
        """Prefixo usado para o getitem e setitem dos stats.

        Exemplo: prefix = 'base_' e name do getitem = 'attack', o atributo que
        será acessado é o 'base_attack'.
        """

    @property
    @abstractmethod
    def entity(self) -> Any:
        """Entidade que contém as estatíticas base."""

    @property
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        """Retorna as classes de enums que podem ser usadas para o getitem e
        setitem dessa objeto.
        """

        return (BaseStatsEnum,)

    @property
    def telegram_text(self) -> str:
        text = "\n".join(
            f"*{member.name.title()}*: {self[member]}"
            for enum in self.enum_stats
            for member in enum
        )

        return text
