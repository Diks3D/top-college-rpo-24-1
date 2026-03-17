from game.game_units import *

hero = Hero("Student", 250, 50)
enemy1 = Goblin("HeroCutter")
enemy2 = Dragon("FireBall")
enemy3 = Dragon("Looser", 50, 15)

enemy1.attack(hero)
enemy3.attack(hero)

hero.attack(enemy2)