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