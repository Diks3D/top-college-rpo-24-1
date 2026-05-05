import re

class SimpleAccount():
    def __init__(self, name, email):
        self.name = name #public attribute
        self.__email = email #private attribute
        self._type = "simple" #protected attribute

    # Setter
    def set_email(self, email: str) -> None:
        self.__email = email

    def hello(self):
        return f"Account ({self._type} with name: {self.name} and Email: {self.__email})"

simple_acc = SimpleAccount("IAm", "i-am@no-domain.net")
print(simple_acc.name)
try:
    print(simple_acc.__email)
except AttributeError as ex:
    print(f"Error: {ex}")
print(simple_acc._type)
print(simple_acc.hello())
print("-" * 20)

simple_acc.name = "OtherName"
# simple_acc.__email = "new@no-domain.net" #Not do this anywhere
# print(simple_acc.__email)                #Not do this anywhere
simple_acc._type = "notype"
print(simple_acc._type)
print(simple_acc.hello())
print("-" * 20)

class SecretAccount(SimpleAccount):
    def __init__(self, name, email, secret_code = ''):
        super().__init__(name, email)
        self.__code = secret_code
        self._type = "secret"

    # Setter
    def set_secret_code(self, secret_code :str) -> None:
        self.__code = secret_code

    # Getter
    def get_secret_code(self) -> str:
        return self.__code

    # Private method
    def __secret_info(self):  # private method
        return f"Agent has code name: {self.__code}"

    # Public method
    def report(self):  # private method
        return f"Report for user {self.name} ({self._type})\n {self.__secret_info()}"

admin = SecretAccount("NoAdmin", "email.net")
print(admin.hello())
try:
    print(admin.__secret_info())
except AttributeError as ex:
    print(f"Error: {ex}")
print(admin.report())
print("-" * 20)

#admin.__code = "admin_007" #Not do this anywhere
admin.name = "Admin"
admin._SecretAccount__email = "admin@yandex.ru"
admin.set_secret_code("admin_007")
print(admin.hello())
print(admin.report())
print("-" * 20)

admin.set_email("admin@yandex.ru")
print(admin.hello())
print(admin.report())
print("-" * 20)

class BaseAccount():
    min_name_length :int = 2
    email_pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    @classmethod
    def is_valid_email(cls, email):
        return re.match(cls.email_pattern, email) is not None

    def __init__(self, name :str, email :str):
        #self.is_valid_email(email) # Good practice
        self.__name = name      # private attribute
        self.__email = email    # private attribute
        self.__description = "" # private attribute

    # Getter for name
    def get_name(self) -> str:
        return self.__name

    # Setter for name with validation
    def set_name(self, name :str):
        if isinstance(name, str) and len(name) > self.min_name_length:
            self.__name = name
        else:
            raise ValueError(f"Name must be a string longer than {self.min_name_length} characters")

    # Getter for email
    def get_email(self) -> str:
        return self.__email

    # Setter for email with validation
    def set_email(self, email :str) -> None:
        if self.is_valid_email(email):
            self.__email = email
        else:
            raise ValueError(f"Email must contain '@', domain name and be valid!")

base_acc = BaseAccount("User", "no-domain.net")
try:
    base_acc.set_name("My")
except ValueError as ex:
    print(f"Error: {ex}")

try:
    base_acc.set_email("no-domain.ru")
except ValueError as ex:
    print(f"Error: {ex}")

base_acc.set_name("Student")
base_acc.set_email("studentn@yandex.ru")
print(base_acc.get_name())
print(base_acc.get_email())
print("-" * 20)

class WaterTemperature:
    # °C = K - 273.15
    zero_celsius :float = 273.15
    # °F = (K × 9/5) - 459,67
    zero_fahrenheit :float = 459.67

    @staticmethod
    def check_zero_kelvins(value):
        if value < 0:
            raise ValueError(f"Temperature can not be less than 0 kelvin")

    def __init__(self):
        self.__kelvin = 0

    # Getter
    @property
    def kelvin(self) -> float:
        return self.__kelvin

    # Setter
    @kelvin.setter
    def kelvin(self, value :float) -> None:
        self.__kelvin = value

    # Getter
    @property
    def celsius(self) -> float:
        return self.__kelvin + self.zero_celsius

    # Setter
    @celsius.setter
    def celsius(self, value :float) -> None:
        __kelvin = value - self.zero_celsius
        self.check_zero_kelvins(value)
        self.__kelvin = value

    # Calculate property from __kelvin attribute
    @property
    def fahrenheit(self):
        return self.__kelvin * 9 / 5 - self.zero_fahrenheit

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        __kelvin = (value + self.zero_fahrenheit) * 5 / 9
        self.check_zero_kelvins(__kelvin)
        self.__kelvin = __kelvin


water = WaterTemperature()
water.celsius = 0
print(water.kelvin)
print(water.celsius)
print(water.fahrenheit)
print("-" * 20)

water.fahrenheit = 212
print(water.kelvin)
print(water.celsius)
print(water.fahrenheit)
print("-" * 20)

