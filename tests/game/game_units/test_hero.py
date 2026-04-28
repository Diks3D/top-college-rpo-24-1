import pytest
from game.game_units import GameUnits, BattleUnits, UnitsDamage

class TestHero():

    def test_has_hero_superclasses(self, hero):
        assert isinstance(hero, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_class_name',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_has_hero_class_methods(self, method_name, hero):
        assert hasattr(hero, method_name)

    def test_hero_name(self, hero):
        assert hero.get_name() == "Student"

    def test_hero_class_name(self, hero):
        assert hero.get_class_name() == "Hero"

    def test_hero_take_physical_damage(self, hero):
        hero.take_damage(100, UnitsDamage.physical)
        assert hero.health == 50

    def test_hero_take_magical_damage(self, hero):
        hero.take_damage(50, UnitsDamage.magical)
        assert hero.health == 75

    def test_hero_take_other_damage_exeption(self, hero):
        with pytest.raises(ValueError):
            hero.take_damage(50, "custom")

    @pytest.mark.parametrize("damage,alive_state,has_hp_after", [
        (100, False, 50),
        (150, True, 0),
        (200, True, 0)
    ])
    def test_hero_alive_after_damage(self, damage, alive_state, has_hp_after, hero):
        hero.take_damage(damage, UnitsDamage.physical)
        assert hero.health == has_hp_after
        assert hero.is_not_alive() is alive_state

    @pytest.mark.skip
    def test_hero_attack(self):
        pass
