from dataclasses import dataclass

print(1 + 2)
#print(1.__add__(2))
class DbConnection:
    __instance = None

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls._instance = super().__new__(cls)

        return cls.__instance

    def __init__(self, conn_string :str):
        self.__conn_string = conn_string

    @property
    def conn_string(self):
        return self.__conn_string

    def connect(self):
        print(f"Connect to DB with {self.__conn_string}")

    def commit(self):
        print(f"Commit: Save info to DB with {self.__conn_string}")

    def rollback(self):
        print(f"Rollback DB with {self.__conn_string}")

    def disconnect(self):
        print(f"Disconnect from DB")

    # def __del__(self): #Do not use this!
    #     self.disconnect()

db1 = DbConnection("sqlite://test.sqlite")
db2 = DbConnection("sqlite://test2.sqlite")
print("db1 is db2",  db1 is db2)
# print(db1.conn_string)
# print(db2.conn_string)
print("=" * 30)

class User:
    _role : str= "user"

    def __init__(self, name :str, email :str):
        self.__name = name
        self.__email = email

    def __str__(self):
        return f"User with name: {self.__name} and email: {self.__email}"

    def __repr__(self):
        return f"User('{self.__name}', '{self.__email}')"

user1 = User("Student", "student@domain.net")
print("Print user1:", user1)
print("repr(user1):", repr(user1))
print(id(user1))
clone_string = repr(user1)
print(clone_string)
user2 = eval(clone_string)
print("Print user2:",user2)
print("repr(user2):", repr(user2))
print(id(user2))
print("user1 is user2",  user1 is user2)
print([user1, user2])
print("=" * 30)

class DbTransaction:
    def __init__(self, db_connection :DbConnection):
        self.db = db_connection

    def __enter__(self):
        print(">> Начинаем транзакцию...")
        self.db.connect()
        return self.db

    def __exit__(self, exc_type, exc_val, traceback):
        if exc_type is not None: #Any error!
            print(f">> Error: {exc_type.__name__}: {exc_val}. DO ROLLBACK!")
            self.db.rollback()

            return True
        else:
            print(">> No errors in transaction -> DO COMMIT!")
            self.db.commit()

        self.db.disconnect()

    # def __del__(self):
    #     self.db.disconnect() # Not use it!

print(">> Successful scenario:")
# with DbTransaction(db1) as db:
#     db.score = 100
#
# print("")
# print(">> Error scenario ---")
# with DbTransaction(db1) as db:
#     db.score = 200
#     x = 1 / 0  # Except ZeroDivisionError

print(">> Script not finished!")
print("=" * 30)

class Playlist:
    def __init__(self, name: str, tracks: list):
        self.name = name
        self.tracks = tracks

    def __len__(self):
        return len(self.tracks)

my_music = Playlist("Road Trip", ["Track 1", "Track 2", "Track 3"])
print(dir(my_music))
print(len(my_music))
print("=" * 30)

#https://docs.python.org/3/library/dataclasses.html
@dataclass
class Box:
    x :int
    y :int
    z :int

    def __eq__(self, other):
        if isinstance(other, Box):
            return (self.x == other.x and self.y == other.y and self.z == other.z)

        return NotImplemented

box1 = Box(2, 2, 1)
box2 = Box(3, 1, 1)
box3 = Box(2, 2, 1)

print(box1)
print(box2)
print(box3)

print("box1 is box2",  box1 is box2)
print("box1 is box3",  box1 is box3)
