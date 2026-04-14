import pytest

from game.game_units import Hero, Goblin, Dragon, Mage

@pytest.fixture()
def hero():
    hero = Hero("Student", 150, 50)
    return hero

@pytest.fixture()
def goblin():
    return Goblin("GopMan", 50, 10)

@pytest.fixture()
def dragon():
    return Dragon("FireWall", 150, 50, 30)

@pytest.fixture()
def mage():
    return Mage("MegaVolt", 50, 10)