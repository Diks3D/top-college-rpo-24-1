__all__ = [
    "Hero",
    "Dragon",
    "Goblin",
    "Mage"
]

import abc
import enum

class UnitsDamage(enum.StrEnum):
    magical = 'magical'
    physical = 'physical'

class GameUnits(abc.ABC):
    def __init__(self, name):
        assert len(name) > 3
        self.name = name

    def get_name(self):
        return self.name

    def get_class_name(self):
        return self.__class__.__name__

class Npc(abc.ABC):
    pass

class Trader(Npc):
    def __init__(self, store = None):
        self.store = store

    def buy_item(self, item_id):
        pass

    def sell_item(self, item):
        pass

    def show_storage(self):
        for item in self.store:
            print(f"Item {item.name} with ID: {item.id}")

class BattleUnits(abc.ABC):
    def __init__(self, health, damage):
        self.health = health
        self.damage = damage

    @abc.abstractmethod
    def take_damage(self, amount, damage_type):
        pass

    @abc.abstractmethod
    def attack(self, target):
        pass

    def is_not_alive(self):
        return self.health <= 0

class Hero(GameUnits, BattleUnits):
    def __init__(self, name="Noob", health=50, damage=40):
        GameUnits.__init__(self, name)
        BattleUnits.__init__(self, health, damage)
        print(f"A Hero {self.name} was born on this world.")

    def take_damage(self, amount, damage_type=UnitsDamage.physical):
        if damage_type == UnitsDamage.magical:
            self.health -= amount * 1.5
        elif damage_type == UnitsDamage.physical:
            self.health -= amount
        else:
            raise ValueError(f"Type of damage {damage_type} not found in UnitsDamage class")
        if self.is_not_alive():
            self.health = 0

    def attack(self, target):
        print(f"Hero {self.name} attack {target.get_name()} for {self.damage} points")
        target.take_damage(self.damage)

    def __repr__(self):
        return f"Hero('{self.name}', '{self.health}', '{self.damage}')"

class Enemy(GameUnits, BattleUnits):
    def __init__(self, name, health=50, damage=10):
        GameUnits.__init__(self, name)
        BattleUnits.__init__(self, health, damage)
        print(f"{self.get_class_name()} with name {self.name} was born on this world.")

    def take_damage(self, amount, damage_type=UnitsDamage.physical):
        if damage_type == UnitsDamage.magical:
            self.health -= amount * 1.5
        elif damage_type == UnitsDamage.physical:
            self.health -= amount
        else:
            raise ValueError(f"Type of damage {damage_type} not found in UnitsDamage class")

        if self.health <= 0:
            self.health = 0
            print(f"{self.get_class_name()} {self.name} die!")
        else:
            print(f"{self.get_class_name()} {self.name} also has a {self.health} HP now")

    def attack(self, target):
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} for {self.damage} points")
        target.take_damage(self.damage, UnitsDamage.physical)

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', '{self.health}', '{self.damage}')"

class Goblin(Enemy):
    pass

class Mage(Enemy):
    def attack(self, target):
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} for {self.damage * 1.5} points")
        target.take_damage(self.damage, UnitsDamage.magical)

class Dragon(Enemy):
    def __init__(self, name, health=150, damage=10, fire_damage=15):
        super().__init__(name, health, damage)
        self.fire_damage = fire_damage

    def attack(self, target):
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} for {self.damage} points")
        target.take_damage(self.damage, UnitsDamage.physical)
        print(f"{self.get_class_name()} {self.name} attack {target.get_name()} with fire for {self.fire_damage} points")
        target.take_damage(self.fire_damage, UnitsDamage.magical)

    def __repr__(self):
        return f"Dragon('{self.name}', '{self.health}', '{self.damage}', '{self.fire_damage}')"