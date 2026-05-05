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

ROOT_DIR = Path(__file__).parent.parent

ENV = config("ENV", default="production")

LOCALE = config("LOCALE", default="en")

DEBUG = config("DEBUG", default=False, cast=bool)

config_psr = configparser.ConfigParser()
config_psr.read(ROOT_DIR / "settings" / "config.ini" )

HERO_NAMES_FILE_PATH = ROOT_DIR / config_psr[ENV]["HeroNamesFilePath"].strip('"')
ENEMY_NAMES_FILE_PATH = ROOT_DIR / config_psr[ENV]["EnemyNamesFilePath"].strip('"')
ENEMY_CLASSES = config_psr[ENV]["EnemyClasses"].split(",")
BORN_CHANCES = map(lambda x: float(x), config_psr[ENV]["BornChance"].split(","))

# def convert_to_float(config_string :str) -> list:
#     result = []
#     for value in config_string.split(","):
#         result.append(float(value))
#     return result
# BORN_CHANCES = convert_to_float("0.2,0.5,0.3")