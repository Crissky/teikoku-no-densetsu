from dataclasses import dataclass, field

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

    @property
    def telegram_text(self):
        return (
            f"Nome: {self.name}\n"
            f"ID do Imperador: {self.owner_id}\n"
            f"Coor: ({self.x}, {self.y})\n"
            f"Nível: {self.basic_level}\n"
            f"Força: {self.basic_strength}\n"
            f"Destreza: {self.basic_dexterity}\n"
            f"Vitalidade: {self.basic_vitality}\n"
            f"Inteligência: {self.basic_intelligence}\n"
            f"Espírito: {self.basic_spirit}\n"
            f"Fé: {self.basic_faith}\n"
            f"HP: {self.combat_hp}\n"
            f"Ataque Físico: {self.combat_physical_attack}\n"
            f"Defesa Física: {self.combat_physical_defense}\n"
            f"Ataque Mágico: {self.combat_magical_attack}\n"
            f"Defesa Mágica: {self.combat_magical_defense}\n"
            f"Velocidade: {self.combat_speed}\n"
            f"Sorte: {self.combat_luck}\n"
        )


if __name__ == "__main__":
    print(" START LOCAL TEST ".center(79, "="))

    we = WorldEntity(
        name="Teste",
        owner_id=1,
        x=0,
        y=0,
        basic_level=1,
        basic_strength=1,
        basic_dexterity=1,
        basic_vitality=1,
        basic_intelligence=1,
        basic_spirit=1,
        basic_faith=1,
        combat_hp=100,
        combat_physical_attack=10,
        combat_physical_defense=10,
        combat_magical_attack=10,
        combat_magical_defense=10,
        combat_speed=10,
        combat_luck=10,
        damaged=0,
    )

    print("\nWORLDENTITY.TO_DICT")
    print(we.to_dict())

    print("\nWE.TELEGRAM_TEXT")
    print(we.telegram_text)

    print(" END LOCAL TEST ".center(79, "="))
