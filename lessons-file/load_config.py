import os
import json
import configparser
from pathlib import Path
from dotenv import load_dotenv
from decouple import config

# print(__file__)
# print(f"{__file__}/..")
# print(os.path.abspath(f"{__file__}/.."))
# print(os.path.dirname(os.path.abspath(f"{__file__}/..")))
ROOT_DIR = os.path.dirname(os.path.abspath(f"{__file__}/.."))
print(ROOT_DIR)

load_dotenv()
ENV = os.getenv("ENV", "production")
LOCALE = os.getenv("LOCALE", "en")
HERO_NAMES_FILE_PATH = os.getenv("HERO_NAMES_FILE_PATH")
ENEMY_NAMES_FILE_PATH = os.getenv("ENEMY_NAMES_FILE_PATH")

# hero_filename = "resource/hero_names.txt"
# hero_filename_full_path = os.path.abspath("{root}/{filename}".format(root=ROOT_DIR, filename=hero_filename))
# print(hero_filename_full_path)
#
# hero_filename_full_path = ROOT_DIR + os.path.sep + os.path.sep.join(hero_filename.split("/"))
# print(hero_filename_full_path)

def get_full_path(filename):
    return ROOT_DIR + os.path.sep + os.path.sep.join(filename.split("/"))

hero_filename_path = get_full_path(HERO_NAMES_FILE_PATH)
print(hero_filename_path)
os.path.isfile(hero_filename_path)

# file1 = open(hero_filename_path, "r") #r-read, w-write, a-append, r+, w+, a+ r&w, b-binary
# print(file1.readlines())
# for line in file1:
#     print(line)
# file1.close()

hero_names = []
file1 = open(hero_filename_path, "r") #r-read, w-write, a-append, r+, w+, a+ r&w, b-binary
for line in file1:
    hero_names.append(line.strip().strip('"'))
file1.close()
print(hero_names)

enemy_names_path = get_full_path(ENEMY_NAMES_FILE_PATH)
print(enemy_names_path)
os.path.isfile(enemy_names_path)
with open(enemy_names_path, "r") as file:
    # content = file.read()
    # enemy_names = json.loads(content)
    enemy_names = json.load(file)
    print(enemy_names)

config_pr = configparser.ConfigParser()
config_pr.read(get_full_path("settings/config.ini"))
print(config_pr.sections())
# print(config_pr["DEFAULT"]["Debug"])
# print(config_pr[ENV]["EnemyClasses"])
# print(config_pr[ENV]["BornChance"])
# print(config_pr["test"]["EnemyClasses"])
# print(config_pr["test"]["BornChance"])

debug = bool(config_pr[ENV]["Debug"])
print(debug)
if debug is True:
    print(f"{debug} is really True")
else:
    print(f"{debug} is not True!")

print(Path(__file__))
print(Path(__file__).parent)
print(Path(__file__).parent.parent)
print(Path(Path.cwd()).parent)
ROOT_DIR = Path(Path.cwd()).parent

print(ROOT_DIR.as_posix())
print(ROOT_DIR.as_uri())

enemy_names_path = ROOT_DIR / ENEMY_NAMES_FILE_PATH
# print(enemy_names_path) #Это тоже объект Path

ENV = config("ENV")
LOCALE = config("LOCALE", default="en")
DEBUG = config("DEBUG", default=False, cast=bool)
if DEBUG is True:
    print(f"{DEBUG} is True")
else:
    print(f"{DEBUG} is False")
print(f"ENV: {ENV}")
print(f"ENV: {LOCALE}")
print(f"ENV: {DEBUG}")