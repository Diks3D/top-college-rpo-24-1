from game.factories import *
from game.game import Game
from game.service_container import ServiceContainer

hero_names = ["CastIronButt", "ShortLive", "SteelBalls"]
enemy_names = ["HeroCutter", "FireBall", "BigCudgel", "HollowHead", "ZeroBrain"]

config = {
    'enemy_types': ["Dragon", "Goblin", "Mage"],
    'enemy_born_chances': [0.2, 0.5, 0.3]
}
ServiceContainer.set_service('hero_factory', HeroFactory(hero_names))
ServiceContainer.set_service('enemy_factory', EnemyFactory(enemy_names, enemy_names, enemy_names))

game = Game(config)
game.start()
game.battle()