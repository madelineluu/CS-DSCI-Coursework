# CS 210 Winter 2024 Lab 3 Pizza Calc Function
# Author: Madeline Luu
# Credits:
# Description: Define function that calculates cost per square inch

import math as m


def circle_area(diameter):
    """
    (float) -> float

    Given diameter, calculates and returns area of circle.

    Examples:

    >>> circle_area(7)
    38.485
    >>> circle_area(4.5)
    15.904

    """

    area = round((diameter/2)**2 * m.pi, 3)
    return area

def pizza_CPSI(diameter, cost):
    """
    (int, float) -> float

    Given diameter and cost per square inch, calculates
    and returns cost per square inch.

    Examples:

    >>> pizza_CPSI(14,18)
    0.117
    >>> pizza_CPSI(14, 20.25)
    0.132

    """

    cost_per_inch = round(cost / circle_area(diameter), 3)
    return cost_per_inch

# Test
# print(pizza_CPSI(14,18))
# print(pizza_CPSI(14, 20.25))

import doctest
print(doctest.testmod())
