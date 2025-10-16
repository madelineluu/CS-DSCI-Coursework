# CS 210 Winter 2024 Proj 3 Archimedes Method
# Author: Madeline Luu
# Credits:
# Description: Define Archimedes function that estimates pi

import math as m

def pi_arch(num_sides: int) -> float:
    """
    (int) -> float

    Given number of polygon sides, return estimation of pi.
    num_sides must be >= 3

    """

    inner_angle_b = 360 / num_sides
    half_angle_a = inner_angle_b / 2

    one_half_side_s = m.sin(m.radians(half_angle_a))
    side_s = one_half_side_s * 2

    polygon_circumference = num_sides * side_s
    pi = polygon_circumference / 2

    return pi