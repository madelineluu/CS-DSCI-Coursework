# CS 210 Winter 2024 Lab 4
# Author: Madeline Luu
# Credits:
# Description: Practice higher order functions

def hello(first_name):
    """
    (str) -> str

    Given first name as string, print "Hello (first_name)!"
    """

    print("Hello, " + first_name + "!")
    return None

def ciao(first_name):
    """
    (str) -> str

    Given first name, print "Ciao, (first_name)!"
    """

    print("Ciao, " + first_name + "!")
    return None

def greeting(f, first_name):
    """
    (function, str) -> str

    Given greeting function and first name, print greeting using indicated function
    """

    print("Calling", f.__name__)
    return f(first_name)

def add_3(a, b, c):
    """
    (int/float, int/float, int/float) -> int/float

    Given 3 numbers, return their sum
    """

    return a + b + c

def mult_3(a, b, c):
    """
    (int/float, int/float, int/float) -> int/float

    Given 3 numbers, return their product
    """

    return a * b * c

def higher_order(f, a, b, c):
    """
    (function, int/float, int/float, int/float) -> int/float

    Given 3 numbers, call indicated function to compute desired value

    """

    print("Function:", f.__name__)
    print(f.__name__ + "(" + str(a) + ", " + str(b) + ", " + str(c) + ") = " + str(f(a, b, c)))
    print(f(a, b, c))

    return f(a, b, c)
