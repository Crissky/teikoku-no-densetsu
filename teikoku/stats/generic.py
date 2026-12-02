from abc import abstractmethod
from dataclasses import dataclass
from typing import Tuple, Type

from repository.mongo.base import MongoBase
from teikoku.enum.stats import BaseStatsEnum


@dataclass
class GenericStats(MongoBase):

    @property
    @abstractmethod
    def enum_stats(self) -> Tuple[Type[BaseStatsEnum]]:
        """Retorna uma tupla com as classes de enums que são usadas para o
        getitem e setitem desse objeto.
        """
