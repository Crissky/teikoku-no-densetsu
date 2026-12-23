from teikoku.enum.generic import GenericEnum


class GenericStatsEnum(GenericEnum):
    @property
    def is_modifiable_stats(self) -> bool:
        raise NotImplementedError(
            "is_modifiable_stats precisa ser implementado nas subclasses."
        )


class BasicStatsEnum(GenericStatsEnum):
    LEVEL = "level"
    STRENGTH = "strength"
    DEXTERITY = "dexterity"
    VITALITY = "vitality"
    INTELLIGENCE = "intelligence"
    SPIRIT = "spirit"
    FAITH = "faith"

    @property
    def is_modifiable_stats(self) -> bool:
        return self in (
            self.STRENGTH,
            self.DEXTERITY,
            self.VITALITY,
            self.INTELLIGENCE,
            self.SPIRIT,
            self.FAITH,
        )


class CombatStatsEnum(GenericStatsEnum):
    HP = "hp"
    PHYSICAL_ATTACK = "physical_attack"
    PHYSICAL_DEFENSE = "physical_defense"
    MAGICAL_ATTACK = "magical_attack"
    MAGICAL_DEFENSE = "magical_defense"
    SPEED = "speed"
    LUCK = "luck"

    @property
    def is_modifiable_stats(self) -> bool:
        return self in (
            self.HP,
            self.PHYSICAL_ATTACK,
            self.PHYSICAL_DEFENSE,
            self.MAGICAL_ATTACK,
            self.MAGICAL_DEFENSE,
            self.SPEED,
            self.LUCK,
        )
