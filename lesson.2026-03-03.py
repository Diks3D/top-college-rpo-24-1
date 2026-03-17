class GameUnits:
    def __init__(self, name, health=200, damage=30):
        self.name = name
        self.health = health
        self.damage = damage

    def get_name(self):
        return self.name

    def get_class_name(self):
        return self.__class__.__name__

class Hero(GameUnits):
    def take_damage(self, amount):
        self.health -= amount

    def is_alive(self):
        return self.health < 0

    def attack(self, target):
        print(f"Hero {self.name} attack {target.get_name()} for {self.damage} points")
        target.take_damage(self.damage)

class Enemy(GameUnits):
    def __init__(self, name, health=50, damage=10):
        super().__init__(name, health, damage)
        self.enemy_name = name
        print(f"{self.get_class_name()} with name {self.name} was born on this world.")

    def is_alive(self):
        return self.health < 0

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            print(f"{self.get_class_name()} {self.name} die!")
        else:
            print(f"{self.get_class_name()} {self.name} also has a {self.health} HP now")

    def attack(self, target):
        print(f"Enemy {self.name} attack {target.get_name()} for {self.damage} points")
        target.take_damage(self.damage)

class Goblin(Enemy):
    pass

class Dragon(Enemy):
    def __init__(self, name, health=150, damage=10, fire_damage=15):
        super().__init__(name, health, damage)
        self.fire_damage = fire_damage

    def attack(self, target):
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} for {self.damage} points")
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} with fire for {self.fire_damage} points")
        target.take_damage(self.damage + self.fire_damage)

hero = Hero("Student", 250, 50)
enemy1 = Goblin("HeroCutter")
enemy2 = Dragon("FireBall")
enemy3 = Dragon("Looser", 50, 15)

enemy1.attack(hero)
enemy3.attack(hero)

hero.attack(enemy2)