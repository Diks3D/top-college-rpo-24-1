import pytest
from game.game_units import GameUnits, BattleUnits, UnitsDamage

class TestGDragon():

    def test_has_hero_superclasses(self, dragon):
        assert isinstance(dragon, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_class_name',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_has_dragon_class_methods(self, method_name, dragon):
        assert hasattr(dragon, method_name)

    def test_dragon_name(self, dragon):
        assert dragon.get_name() == "FireWall"

    def test_dragon_class_name(self, dragon):
        assert dragon.get_class_name() == "Dragon"

    def test_dragon_take_physical_damage(self, dragon):
        dragon.take_damage(50, UnitsDamage.physical)
        assert dragon.health == 100

    def test_dragon_take_magical_damage(self, dragon):
        dragon.take_damage(50, UnitsDamage.magical)
        assert dragon.health == (150 - 50 * 1.5)

    def test_dragon_take_other_damage_exeption(self, dragon):
        with pytest.raises(ValueError):
            dragon.take_damage(50, "custom")

    @pytest.mark.parametrize("damage,alive_state,has_hp_after", [
        (100, False, 50),
        (150, True, 0),
        (200, True, 0)
    ])
    def test_dragon_alive_after_damage(self, damage, alive_state, has_hp_after, dragon):
        dragon.take_damage(damage, UnitsDamage.physical)
        assert dragon.health == has_hp_after
        assert dragon.is_not_alive() is alive_state

    @pytest.mark.skip
    def test_dragon_attack(self):
        pass
