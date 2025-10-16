# CS 122 Fall 2023 Project 2 Pythagorean Theorem
# Author: Madeline Luu
# Partner: 
# Description: Create a function that calculates side lengths of triangles


# Problem: Create two functions to calculate a missing side using the Pythagorean Theorem.

import math 

# Calculate missing side c
def calc_side_c ( a, b ):

    # Write equation calculating hypotenuse c
    result = round (math.sqrt (math.pow (a, 2) + math.pow (b, 2)), 2)
    return result


# Calculate missing side a or b
def calc_side_ab (ab, c): 

    # Write equation calculate side a or b
    result = round (math.sqrt (math.pow (c, 2) - math.pow (ab, 2)), 2)
    return result

# Test values
print("c = ", str(calc_side_c (5, 10)))
print("a/b = ", str(calc_side_ab (4, 8)))

# References:
    # Pythagorean Theorem Calculator https://www.rapidtables.com/calc/math/pythagorean-calculator.html 
    # Math Forum: Ask Dr. Math: Pythagorean Theorem http://mathforum.org/dr.math/faq/faq.pythagorean.html
    # Mathematical Functions - Python https://docs.python.org/3/library/math.html 