from dataclasses import InitVar, dataclass, field

from repository.mongo.base import MongoBase
from teikoku.stats.basic import BasicStats
from teikoku.stats.combat import CombatStats
from teikoku.stats.modifier_list import ModifierStatsList


@dataclass
class WorldEntity(MongoBase):
    name: str
    owner_id: int
    x: int
    y: int
    basic_level: int
    basic_strength: int
    basic_dexterity: int
    basic_vitality: int
    basic_intelligence: int
    basic_spirit: int
    basic_faith: int
    combat_hp: int
    combat_physical_attack: int
    combat_physical_defense: int
    combat_magical_attack: int
    combat_magical_defense: int
    combat_speed: int
    combat_luck: int
    damaged: int
    stat_modifier_list: ModifierStatsList = field(
        default_factory=ModifierStatsList
    )

    UPDATABLE_ATTR_LIST = ()

    def __post_init__(self):
        self.basic_stats = BasicStats(_entity=self)
        # self.combat_stats = CombatStats(_entity=self)

        super().__post_init__()
