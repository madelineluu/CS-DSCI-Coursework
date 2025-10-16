# code demo
# Madeline Luu

"""
Create a Python class named 'Triangle'.
Then, create two sub-classes "EquilateralTriangle" and "IsoscelesTriangle"
to inherit from Triangle.

1. Triangle class has three attributes:
    - a, b, c to represent three sides of a triangle
    - they are of integer type

2. Triangle class has a function area() to calculate the area:
   - returns a float
   - Formula: s = (a + b + c) / 2
              area = math.sqrt(s * (s - a) * (s - b) * (s - c))
     Note: a, b, c are just placeholders

3. Equilateral triangle:
   - a to represent one side of a triangle
   - In an equilateral triangle: a = b = c
   - use super() to call its parent's constructor

4. Override the area() function:
   - returns a float
   - Formula: math.sqrt(3) * a * a / 4

5. Isosceles triangle:
   - a, c
   - In an Isosceles triangle: a = b
   - use super() to call its parent's constructor

6. Override the area() function:
   - returns a float
   - Formula: 0.5 * math.sqrt(a * a - 0.25 * c * c) * c"""

import math

class Triangle:

    def __init__(self, a:int, b:int, c:int) -> None:
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        s = (self.a + self.b + self.c) / 2
        area = math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
        return area
    

class EquilateralTriangle(Triangle):

    def __init__(self, a: int) -> None:
        super().__init__(a, a, a)

    def area(self) -> float:
        area = math.sqrt(3) * self.a * self.a / 4
        return area
    
class IsoscelesTriangle(Triangle):
    
    def __init__(self, a: int, c: int) -> None:
        super().__init__(a, a, c)

    def area(self) -> float:
        area = 0.5 * math.sqrt(self.a * self.a - 0.25 * self.c * self.c) * self.c
        return area
    

if __name__ == "__main__":
    t1 = Triangle(4, 13, 15)
    print("area of t1= ", "{:.2f}".format(t1.area()))
    t2 = EquilateralTriangle(10)
    print("area of t2= ", "{:.2f}".format(t2.area()))
    t3 = IsoscelesTriangle(6, 8)
    print("area of t3= ", "{:.2f}".format(t3.area()))