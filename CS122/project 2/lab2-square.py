# CS 122 Fall 2023 Lab 2
# Author: Madeline Luu
# Partner: 
# Description: Create a function that returns the square of any positive integer

import math

# Define function that accepts number
def square(num):

# Multiply number by itself
    result = num * num

# Return the result
    return result

# Test
print(str(square(2)) + ", " + str(square(10)) + ", " + str(square(100)))