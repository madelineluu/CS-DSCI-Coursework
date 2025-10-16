# CS 210 Winter 2024 Proj 3 Monte Carlo Method
# Author: Madeline Luu
# Credits:
# Description: Define Monte Carlo function that estimates pi

import math as m
import random

def pi_mc(num_darts: int) -> float:
    """
    (int) -> float

    Given number of darts to plot, return estimation of pi.

    """

    in_circle = 0
    random.seed(42)

    for i in range(num_darts):
        x = random.random()
        y = random.random()

        d = m.sqrt(x**2 + y**2) # Compute distance from (0,0)
        if d <= 1:
            in_circle += 1

    pi = in_circle / num_darts * 4
    return pi

