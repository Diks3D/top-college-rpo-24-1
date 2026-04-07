import random
from importlib import import_module
from game.game_units import *
from game.factories import *

hero_names = ["CastIronButt", "ShortLive", "SteelBalls"]
hero_factory = HeroFactory(hero_names)
hero = hero_factory.create()

enemies = []
enemy_types = ["Dragon", "Goblin", "Mage"]
enemy_born_chances = [0.2, 0.5, 0.3]
enemy_names = ["HeroCutter", "FireBall", "BigCudgel", "HollowHead", "ZeroBrain"]
enemy_factory = EnemyFactory(enemy_names, enemy_names, enemy_names)
for enemy_class in random.choices(enemy_types, weights=enemy_born_chances, k=4):
    enemies.append(enemy_factory.create(enemy_class))

# game_module = import_module("game.game_units")
# for enemy_class in random.choices(enemy_types, weights=enemy_born_chances, k=4):
#     enemy_name = random.choice(enemy_names)
#     enemy = getattr(game_module, enemy_class)(enemy_name, 50, 15)
#     enemies.append(enemy)

for i in range(0, len(enemies)):
    random.shuffle(enemies)
    for index, enemy in enumerate(enemies):
        #print(f"{enemy.get_class_name()}: {enemy.get_name()}")

        enemy.attack(hero)
        if hero.is_not_alive():
            print("Game Over")
            exit(0)

        hero.attack(enemy)
        if enemy.is_not_alive():
            enemies.pop(index)

print(f"Hero with name {hero.name} win with {hero.health} HP")