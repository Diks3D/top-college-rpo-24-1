import abc

class SimpleClass():
    class_counter: int = 0

    def __init__(self, name):
        self.name = name
        self.instance_counter: int = 0

    def ping_instance_counter(self) -> None:
        self.instance_counter += 1

    def get_instance_counter(self) -> int:
        return self.instance_counter

    # not working
    def ping_class_counter_vs_instance(self) -> None:
        self.class_counter += 1

    # not working
    def get_class_counter_vs_instance(self) -> int:
        return self.class_counter

    @classmethod
    def ping_class_counter(cls) -> None:
        cls.class_counter += 1

    @classmethod
    def get_class_counter(cls) -> int:
        return cls.class_counter

    @staticmethod
    def print_hello() -> None:
        print("Hello from Class")

def show_object_info(instance :SimpleClass) -> None:
    print(
        f"SimpleClass instance {instance.name}",
        f" instance counter: {instance.get_instance_counter()}"
        f" class counter vs class: {SimpleClass.get_class_counter()}"
        f" class counter as instance method: {instance.get_class_counter()}"
        f" class counter vs instance: {instance.get_class_counter_vs_instance()}"
          )

def show_simple_class_work() -> None:
    for i in range(1,4):
        instance = SimpleClass("Simple-" + str(i))
        show_object_info(instance)

        instance.ping_instance_counter()
        show_object_info(instance)

        SimpleClass.ping_class_counter()
        show_object_info(instance)

        instance.ping_class_counter_vs_instance()
        show_object_info(instance)

        instance.print_hello()
        SimpleClass.print_hello()
        print("-" * 10)

#show_simple_class_work()

class AbstractUser(abc.ABC):
    all_users_count: int = 0
    role: str

    def __init__(self, name):
        self.name = name
        AbstractUser.all_users_count += 1

    # @classmethod
    # def get_role(cls):
    #     return cls.role

    # def get_role(self):
    #     return self.__class__.role

    def get_role(self):
        return self.role

    @classmethod
    def get_all_users_count(cls) -> int:
        return cls.all_users_count

    show_role = get_role

    @staticmethod
    def print_hello() -> None:
        print("Hello from Class AbstractUser")

class Guest(AbstractUser):
    role: str = "guest"

class User(AbstractUser):
    role: str = "user"

class Admin(User):
    admins_count: int = 0
    role: str = "admin"

    def __init__(self, name):
        super().__init__(name)
        self.__class__.admins_count += 1

    @classmethod
    def get_admins_count(cls) -> int:
        return cls.admins_count

def show_user_info(user :AbstractUser) -> None:
    print(
        f"User {user.name} with role {user.get_role()}",
        f", all users: {AbstractUser.get_all_users_count()}"
    )

def show_users_classes_work() -> None:
    all_users = []
    admins = []
    for i in range(1, 4):
        admin = Admin("Admin-" + str(i))
        admins.append(admin)
        all_users.append(admin)
        show_user_info(admin)

    guest = Guest("Guest")
    all_users.append(guest)
    show_user_info(guest)
    user1 = User("User-1")
    all_users.append(user1)
    show_user_info(user1)
    user2 = User("User-2")
    all_users.append(user2)
    show_user_info(user2)

    print(f"User {user2.name} with {user2.show_role()}")

    print(f"Admins count: {Admin.get_admins_count()}")
    print(f"Admins users count: {admin.get_all_users_count()}")
    print(f"All users count: {AbstractUser.get_all_users_count()}")
    print("-" * 15)
    print(f"Count of user list: {len(all_users)}")
    print(f"Count of admin list: {len(admins)}")

    for user in all_users:
        user.print_hello()

#show_users_classes_work()