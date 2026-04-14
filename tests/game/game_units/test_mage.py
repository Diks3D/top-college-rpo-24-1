import pytest
from game.game_units import GameUnits, BattleUnits, UnitsDamage

class TestMage():

    def test_has_hero_superclasses(self, mage):
        assert isinstance(mage, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_class_name',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_has_mage_class_methods(self, method_name, mage):
        assert hasattr(mage, method_name)

    def test_mage_name(self, mage):
        assert mage.get_name() == "MegaVolt"

    def test_mage_class_name(self, mage):
        assert mage.get_class_name() == "Mage"

    def test_mage_take_physical_damage(self, mage):
        mage.take_damage(40, UnitsDamage.physical)
        assert mage.health == 10

    def test_mage_take_magical_damage(self, mage):
        mage.take_damage(20, UnitsDamage.magical)
        assert mage.health == 20

    def test_mage_take_other_damage_exeption(self, mage):
        with pytest.raises(ValueError):
            mage.take_damage(50, "custom")

    @pytest.mark.parametrize("damage,alive_state,has_hp_after", [
        (40, False, 10),
        (50, True, 0),
        (60, True, 0)
    ])
    def test_mage_alive_after_damage(self, damage, alive_state, has_hp_after, mage):
        mage.take_damage(damage, UnitsDamage.physical)
        assert mage.health == has_hp_after
        assert mage.is_not_alive() is alive_state

    @pytest.mark.skip
    def test_mage_attack(self):
        pass
