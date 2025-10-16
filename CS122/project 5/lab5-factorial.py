# CS 122 Fall 2023 Lab 5 Factorial
# Author: Madeline Luu
# Partner: 
# Description: Use math module of factorials to create function

import math 

def factorial(num):
    """
    Function computes factorial of inputted number
    """
    # Convert number to integer
    num = int(num)
    # If number < 0 print error and return None
    if num < 0:
        result = None
    # If number == 0 return 1
    elif num == 0:
        result = 1
    # If number > 0
    elif num > 0:
        # Initialize total to 1
        # Loop from 1 to number
            # total = total * loop value
        result = 1
        for i in range(1, num + 1):
            result = result * i
        

    # Return total
    return result

# print(factorial(5))

def test_factorial(num, show):
    errors = 0
    range_num = num + 1
    show = False

    for i in range(range_num):
        x = factorial(i)
        y = math.factorial(i)
        if show == True:
            print(str(num)+ " : " + str(x) + " " + str(y))

    if x != y:
        errors = errors + 1
    
    print("Errors " + "(" + str(num) + "): " + str(errors))

# test_factorial(5, True)

n = input("Enter factorial number: ")
int(n)
print(factorial(n))
