__all__ = [
    "EnemyNamesDTO",
    "HeroFactory",
    "EnemyFactory"
]

import abc
import random
from dataclasses import dataclass

from .game_units import *

@dataclass
class EnemyNamesDTO:
    dragon_names: list = None
    goblin_names: list = None
    mage_names: list = None

    @classmethod
    def from_dict(cls, dict :dict):
        return EnemyNamesDTO(dict.get("dragon_names"), dict.get("goblin_names"), dict.get("mage_names"))

class GameUnitFactory(abc.ABC):

    @abc.abstractmethod
    def create(self):
        pass

class HeroFactory(GameUnitFactory):
    def __init__(self, hero_names):
        self.hero_names = hero_names

    def create(self):
        return Hero(random.choice(self.hero_names), 300, 50)

class EnemyFactory(GameUnitFactory):
    def __init__(self, enemy_names :EnemyNamesDTO):
        self.dragon_names = enemy_names.dragon_names
        self.goblin_names = enemy_names.goblin_names
        self.mage_names = enemy_names.mage_names

    def create(self, enemy_type):
        match enemy_type:
            case "Dragon":
                return Dragon(
                    random.choice(self.dragon_names),
                    random.randint(60, 80),
                    40,
                    25
                )
            case "Goblin":
                return Goblin(
                    random.choice(self.goblin_names),
                    random.randint(40, 55),
                    40,
                )
            case "Mage":
                return Mage(
                    random.choice(self.mage_names),
                    30,
                    40
                )

        raise Exception("Type on Enemy {enemy_type} not usable!")