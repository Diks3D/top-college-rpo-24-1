import abc

class Figure2D(abc.ABC):
    @abc.abstractmethod
    def get_perimeter(self):
        pass

    @abc.abstractmethod
    def get_area(self):
        pass

    def get_type(self):
        return self.__class__.__name__

class Rectangle(Figure2D):
    def __init__(self, side_a, side_b):
        self.__side_a = side_a
        self.__side_b = side_b

    def get_perimeter(self):
        return 2 * (self.__side_a + self.__side_b)

    def get_area(self):
        return self.__side_a * self.__side_b

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

class Circle(Figure2D):
    PI = 3.1415

    def __init__(self, radius):
        self.__radius = radius

    def get_perimeter(self):
        return 2 * self.PI * self.__radius

    def get_area(self):
        return self.PI * self.__radius ** 2

    def get_circumference(self):
        return self.get_perimeter()

def print_area(figure):
    print(f"Area of {figure.get_type()}: {figure.get_area():.2f}")

def print_perimeter(figure):
    print(f"Perimeter of {figure.get_type()}: {figure.get_perimeter():.2f}")

def show_figures():
    #figure = Figure2D()     #!Ошибка - так нельзя
    rect = Rectangle(30, 50)
    square = Square(30)
    circle = Circle(25)

    for item in [rect, square, circle]:
        print(f"Figure: {item.get_type()}")
        print_area(item)
        print_perimeter(item)

    print("A circle also has a circumference equal to perimeter: {:.2f}".format(circle.get_circumference()))