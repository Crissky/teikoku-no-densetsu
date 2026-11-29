from teikoku.enum.generic import GenericEnum


class BaseStatsEnum(GenericEnum): ...


class BasicStatsEnum(BaseStatsEnum):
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


class CombatStatsEnum(BaseStatsEnum):
    HP = "hp"
    PHYSICAL_ATTACK = "physical_attack"
    PHYSICAL_DEFENSE = "physical_defense"
    MAGICAL_ATTACK = "magical_attack"
    MAGICAL_DEFENSE = "magical_defense"
    SPEED = "speed"
    LUCK = "luck"
