__all__ = [
    "ROOT_DIR",
    "ENV",
    "LOCALE",
    "DEBUG",
    "HERO_NAMES_FILE_PATH", "ENEMY_NAMES_FILE_PATH",
    "ENEMY_CLASSES",
    "BORN_CHANCES"
]


import configparser
from pathlib import Path
from decouple import config

ROOT_DIR = Path(Path.cwd())

ENV = config("ENV", default="production")

LOCALE = config("LOCALE", default="en")

DEBUG = config("DEBUG", default=False, cast=bool)

config_psr = configparser.ConfigParser()
config_psr.read(ROOT_DIR / "settings" / "config.ini" )

def convert_to_float(config_string :str) -> list:
    result = []
    for value in config_string.split(","):
        result.append(float(value))
    return result

HERO_NAMES_FILE_PATH = ROOT_DIR / "resources/hero_names.txt"
ENEMY_NAMES_FILE_PATH = ROOT_DIR / "resources/enemy_names.json"
ENEMY_CLASSES = "Dragon,Goblin,Mage".split(",")
BORN_CHANCES = convert_to_float("0.2,0.5,0.3")

# HERO_NAMES_FILE_PATH = config_psr["develop"]["HeroNamesFilePath"]
# ENEMY_NAMES_FILE_PATH = config_psr["develop"]["HeroNamesFilePath"]
# ENEMY_CLASSES = config_psr["develop"]["EnemyClasses"]
# BORN_CHANCES = config_psr["develop"]["BornChance"]