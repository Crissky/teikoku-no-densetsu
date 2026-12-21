from dataclasses import dataclass

from teikoku.stats.base import BaseStats


@dataclass
class CombatStats(BaseStats):
    UPDATABLE_ATTR_LIST = ()
