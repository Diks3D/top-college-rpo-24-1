import pytest
from game.game_units import GameUnits, BattleUnits, UnitsDamage

class TestGoblin():

    def test_has_hero_superclasses(self, goblin):
        assert isinstance(goblin, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_class_name',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_has_goblin_class_methods(self, method_name, goblin):
        assert hasattr(goblin, method_name)

    def test_goblin_name(self, goblin):
        assert goblin.get_name() == "GopMan"

    def test_goblin_class_name(self, goblin):
        assert goblin.get_class_name() == "Goblin"

    def test_goblin_take_physical_damage(self, goblin):
        goblin.take_damage(40, UnitsDamage.physical)
        assert goblin.health == 10

    def test_goblin_take_magical_damage(self, goblin):
        goblin.take_damage(20, UnitsDamage.magical)
        assert goblin.health == 20

    def test_goblin_take_other_damage_exeption(self, goblin):
        with pytest.raises(ValueError):
            goblin.take_damage(50, "custom")

    @pytest.mark.parametrize("damage,alive_state,has_hp_after", [
        (40, False, 10),
        (50, True, 0),
        (60, True, 0)
    ])
    def test_goblin_alive_after_damage(self, damage, alive_state, has_hp_after, goblin):
        goblin.take_damage(damage, UnitsDamage.physical)
        assert goblin.health == has_hp_after
        assert goblin.is_not_alive() is alive_state

    @pytest.mark.skip
    def test_goblin_attack(self):
        pass
