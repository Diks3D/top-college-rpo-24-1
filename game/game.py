__all__ = [
    "Game"
]

import random
import json
from settings import *
from .factories import *
from .service_container import ServiceContainer

class Game():
    def __init__(self):
        self.hero=None
        self.enemies=[]
        hero_names = []
        with open(HERO_NAMES_FILE_PATH, "r") as file:
            for line in file:
                hero_names.append(line.strip().strip('"'))

        with open(ENEMY_NAMES_FILE_PATH, "r") as file:
            enemy_names = EnemyNamesDTO.from_dict(json.load(file))

        ServiceContainer.set_service('hero_factory', HeroFactory(hero_names))
        ServiceContainer.set_service('enemy_factory', EnemyFactory(enemy_names))

    def start(self):
        hero = self.load_hero()
        if hero is None:
            hero = self.create_hero()
        self.hero = hero

        enemy_factory = ServiceContainer.get_service('enemy_factory')
        for enemy_class in random.choices(ENEMY_CLASSES, weights=BORN_CHANCES, k=4):
            self.enemies.append(enemy_factory.create(enemy_class))

    def load_hero(self):
        return None

    def create_hero(self):
        hero_factory = ServiceContainer.get_service('hero_factory')
        return hero_factory.create()

    def save_hero(self):
        pass

    def battle(self):
        for i in range(0, len(self.enemies)):
            random.shuffle(self.enemies)
            for index, enemy in enumerate(self.enemies):
                # print(f"{enemy.get_class_name()}: {enemy.get_name()}")

                enemy.attack(self.hero)
                if self.hero.is_not_alive():
                    print("Game Over")
                    exit(0)

                self.hero.attack(enemy)
                if enemy.is_not_alive():
                    self.enemies.pop(index)

        print(f"Hero with name {self.hero.name} win with {self.hero.health} HP")
