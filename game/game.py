__all__ = [
    "Game"
]

import random
from .service_container import ServiceContainer

class Game():
    def __init__(self, config=None):
        self.hero=None
        self.enemies=[]
        if config is None:
            self.config={}
        else:
            self.config=config

    def start(self):
        hero = self.load_hero()
        if hero is None:
            hero = self.create_hero()
        self.hero = hero

        enemy_types = self.config.get('enemy_types')
        enemy_born_chances = self.config.get('enemy_born_chances')
        enemy_factory = ServiceContainer.get_service('enemy_factory')
        for enemy_class in random.choices(enemy_types, weights=enemy_born_chances, k=4):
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
