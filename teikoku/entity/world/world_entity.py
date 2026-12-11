from dataclasses import InitVar, field
from typing import List

from repository.mongo.base import MongoBase
from teikoku.entity.unit.stats_modifier import StatModifier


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
    base_strength: InitVar[int]
    base_dexterity: InitVar[int]
    base_vitality: InitVar[int]
    base_intelligence: InitVar[int]
    base_spirit: InitVar[int]
    base_faith: InitVar[int]
    base_hp: InitVar[int]
    base_physical_attack: InitVar[int]
    base_physical_defense: InitVar[int]
    base_magical_attack: InitVar[int]
    base_magical_defense: InitVar[int]
    base_speed: InitVar[int]
    base_luck: InitVar[int]
    stat_modifier_list: InitVar[List[StatModifier]] = field(default=None)
