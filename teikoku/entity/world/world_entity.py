from dataclasses import InitVar, field
from typing import List

from repository.mongo.base import MongoBase
from teikoku.entity.unit.stats_modifier import StatModifier
from teikoku.stats.modifier_list import ModifierStatsList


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
    basic_hp: InitVar[int]
    basic_physical_attack: InitVar[int]
    basic_physical_defense: InitVar[int]
    basic_magical_attack: InitVar[int]
    basic_magical_defense: InitVar[int]
    basic_speed: InitVar[int]
    basic_luck: InitVar[int]
    damaged: InitVar[int]
    stat_modifier_list: InitVar[ModifierStatsList] = field(
        default=ModifierStatsList
    )
