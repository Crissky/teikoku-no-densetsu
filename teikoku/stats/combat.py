from dataclasses import dataclass

from teikoku.stats.generic import GenericStats


@dataclass
class CombatStats(GenericStats):
    UPDATABLE_ATTR_LIST = ()
