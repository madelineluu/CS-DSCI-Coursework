import math

class Shape3D:

    def __init__(self):
        raise NotImplementedError("Abstract class cannot be instantiated")

    def volume(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")

    def area(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")

    def print_info(self):
        return f"Area: {self.area()}, Volume: {self.volume()}"

class Cylinder(Shape3D):

    def __init__(self, radius: float, height: float):
        self.radius = radius
        self.height = height

    def volume(self) -> float:
        return math.pi * self.radius ** 2 * self.height

    def area(self) -> float:
        return 2*math.pi* pow(self.radius, 2) + 2*math.pi*self.radius*self.height


class Cuboid(Shape3D):

    def __init__(self, width: float, length: float, height: float):
        self.width = width
        self.length = length
        self.height = height

    def volume(self) -> float:
        return self.height * self.length * self.width

    def area(self) -> float:
        return 2*(self.width * self.height + self.width * self.length + self.length * self.height)

class Cube(Cuboid):

    def __init__(self, width: float):
        super().__init__(width, width, width)

