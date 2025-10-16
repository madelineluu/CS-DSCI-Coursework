# CS 122 Fall 2023 Lab 4 Calendar
# Author: Madeline Luu
# Partner: 
# Description: Use Python operators and conditionals to create calendar-related functions.

def get_full_month(x):
    """
    Accepts a single integer number from 1 through 12 and returns the full name of the month (e.g. January, February)
    Returns an empty string if the month number is not 1 through 12, using compound chained conditional
    Prints an error in the following format if the month number is invalid where xx is the invalid argument value
    """
    result = x
        
    if x == 1:
        result = str(x) + " January"
    elif x == 2:
        result = str(x) + " February"
    elif x == 3:
        result = str(x) + " March"
    elif x == 4:
        result = str(x) + " April"
    elif x == 5:
        result = str(x) + " May"
    elif x == 6:
        result = str(x) + " June"
    elif x == 7:
        result = str(x) + " July"
    elif x == 8:
        result = str(x) + " August"
    elif x == 9:
        result = str(x) + " September"
    elif x == 10:
        result = str(x) + " October"
    elif x == 11:
        result = str(x) + " November"
    elif x == 12:
        result = str(x) + " December"    
    else: 
        print ("Must be an integer between 1 and 12 (" + str(x) + " is invalid).")

    return result


def test_get_full_month(y):
    """
    Create a void function test_get_full_month() that contains a for loop to test your function.
    Call back to get_full_month.
    """

    for i in range(y):
        print(get_full_month(i))

# Test for range of 14
test_get_full_month(14)


def is_leap_year(year):
    """
    Create a function called is_leap_year() that accepts a single integer number and will return 
    either True if the parameter is a leap year, or False if the parameter is not a leap year.
    Use the modulus operator (%) and conditional statements
    """
    is_leap = False
    if year % 4 == 0:
        if year % 100 != 0 or year % 400 == 0:
            is_leap = True
    
    return is_leap

def test_is_leap_year(start_year, end_year):
    for i in range(start_year, end_year + 1):
        if is_leap_year(i) != False:
            print(is_leap_year(i))

test_is_leap_year(1996, 2112)

