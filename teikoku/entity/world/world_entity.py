from dataclasses import InitVar, dataclass, field

from repository.mongo.base import MongoBase
from teikoku.stats.modifier_list import ModifierStatsList


@dataclass
class WorldEntity(MongoBase):
    name: str
    owner_id: int
    x: InitVar[int]
    y: InitVar[int]
    basic_level: InitVar[int]
    basic_strength: InitVar[int]
    basic_dexterity: InitVar[int]
    basic_vitality: InitVar[int]
    basic_intelligence: InitVar[int]
    basic_spirit: InitVar[int]
    basic_faith: InitVar[int]
    combat_hp: InitVar[int]
    combat_physical_attack: InitVar[int]
    combat_physical_defense: InitVar[int]
    combat_magical_attack: InitVar[int]
    combat_magical_defense: InitVar[int]
    combat_speed: InitVar[int]
    combat_luck: InitVar[int]
    damaged: InitVar[int]
    stat_modifier_list: InitVar[ModifierStatsList] = field(
        default=ModifierStatsList
    )

    UPDATABLE_ATTR_LIST = ()
