# CS 122 Fall 2023 Project 4 Year Day Version 2
# Author: Madeline Luu
# Partner: 
# Description: Use outline and version 1 to code refactored solution to find Month, day, year given prompted inputs.


# 1. Import is_leap_year function from Lab 4.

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


# 2. Add fruitful valid_year(year) function that executes year validity checks and prints error if invalid. Have function 
#    return True or False if year is valid or invalid.

def valid_year(year):
    if year > 0:
        x = True
    else:
        x = False
        print("Year must be > 0")
        exit()

    return x


# 3. Add fruitful valid_day_of_year(year, day_of_year) function for day validity checks, calling is_leap_year function to 
#    verify validity. Print error and return True/False. 

def valid_day_of_year(year, day_of_year):
    if day_of_year > 0:
        x = True
    else:
        x = False
        print("Day of year must be > 0")
        exit()

    if is_leap_year(year) == True:
        if day_of_year <= 366:
            x = True
        else: 
            x = False
            print("Day of year must be <= 366")
            exit()

    if is_leap_year(year) == False:
        if day_of_year <= 365:
            x = True
        else:
            x = False
            print("Day of year must be <= 365")
            exit()

    return x


# 4. Add fruitful functions input_year() and input_day_of_year(year) that prompt for user input. If year or day is invalid, return 0. 
#    If valid, return inputted number. Call valid_year() and valid_day_of_year() functions to verify.

def input_year():
    year = int(input("Enter year: "))

    if valid_year(year) == True:
        result = year
    else:
        result = 0

    return result

def input_day_of_year(year):
    day_of_year = int(input("Enter day of year: "))

    if valid_day_of_year(year, day_of_year) == True:
        x = day_of_year
    else:
        x = 0
    
    return x


# 5. Add fruitful get_days_in_year(year) that returns 0 if invalid or the # of days in inputted year if valid. 

def get_days_in_year(year):
    
    if is_leap_year(year) == True:
        days_in_year = 366
    elif is_leap_year(year) == False: 
        days_in_year = 365
    else:
        days_in_year = 0

    return days_in_year


# 6. Add fruitful determine_month(year, day_of_year) function that determines which month the day_of_year falls in. Return month as integer and 0, if invalid.

def determine_month(year, day_of_year):

    if is_leap_year(year) == True:
        days_in_february = 29
    else:
        days_in_february = 28

    if day_of_year <= 31:
        month_number = 1
    elif day_of_year <= 31 + days_in_february:
        month_number = 2
    elif day_of_year <= 31 + days_in_february + 31:
        month_number = 3
    elif day_of_year <= 31 + days_in_february + 31 + 30:
        month_number = 4
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31:
        month_number = 5
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30:
        month_number = 6
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31:
        month_number = 7
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31:
        month_number = 8
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30:
        month_number = 9
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31:
        month_number = 10
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30:
        month_number = 11
    elif day_of_year <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 31:
        month_number = 12
    else:
        month_number = 0

    return month_number


# 7. Add fruitful valid_month(month) function that tests, 0 < month <= 12. Return True or False, with error output of "Month must be > 0" 
#    and "Month must be <= 12"

def valid_month(month_number):
    if month_number <= 0:
        x = False
        print("Month must be > 0")
    else:
        x = True

    if month_number > 12:
        x = False
        print("Month must be <= 12")
    else:
        x = True
    
    return x


# 8. Add fruitful translate_month(month) function that returns full name of the month for its given numerical value. (ex. 1 --> 'January'). 
#    Return an empty string if month is invalid.

def translate_month(year, day_of_year):

    month_number = determine_month(year, day_of_year)

    if month_number == 1:
        month = "January"
    elif month_number == 2:
        month = "February"
    elif month_number == 3:
        month = "March"
    elif month_number == 4:
        month = "April"
    elif month_number == 5:
        month = "May"
    elif month_number == 6:
        month = "June"
    elif month_number == 7:
        month = "July"
    elif month_number == 8:
        month = "August"
    elif month_number == 9:
        month = "September"
    elif month_number == 10:
        month = "October"
    elif month_number == 11:
        month = "November"
    elif month_number == 12:
        month = "December"
    else:
        month = ""

    return month


# 9. Add fruitful get_days_in_month(year, month) function that returns the # of days in the given month of the inputted year. Return 0 
#    if invalid.

def get_days_in_month(year, month_number, day_of_year):

    if is_leap_year(year) == True:
        days_in_february = 29
    else:
        days_in_february = 28

    if month_number == 1:
        day = day_of_year
    elif month_number == 2:
        day = day_of_year - 31
    elif month_number == 3:
        day = day_of_year - 31 - days_in_february
    elif month_number == 4:
        day = day_of_year - 31 - days_in_february - 31
    elif month_number == 5:
        day = day_of_year - 31 - days_in_february - 31 - 30
    elif month_number == 6:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31
    elif month_number == 7:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30
    elif month_number == 8:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30 - 31
    elif month_number == 9:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30
    elif month_number == 10:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31
    elif month_number == 11:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31 - 30
    elif month_number == 12:
        day = day_of_year - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31 - 30 - 31
    else:
        day = 0

    return day


# 10. Add valid_day(year, month, day) that returns False if the year, month or day are invalid, or True

def valid_day(year, month_number, day):
    if valid_month(month_number) == True and 0 < day <= 31 and 0 < year:
        result = True
    else:
        result = False
        exit()

    return result


# 11. Add fruitful get_date_string(year, month, day) that returns formatted string output (ex. December 1, 2018). If any inputs are 
#    invalid, return an empty string.
  
def get_date_string(year, month_name, day): 
    result = str(month_name) + " " + str(day) + ", " + str(year)

    return result

# 12. Add void start() function that encapsulates steps 2-4. When the start() function is called, it will prompt for user input, then 
#    check for validity of inputs.

def start():
    year = input_year()
    day_of_year = input_day_of_year(year)
    month_number = determine_month(year, day_of_year)
    month_name = translate_month(year, day_of_year)
    day = get_days_in_month(year, month_number, day_of_year)
    
    if valid_day(year, month_number, day) == True:
        print(get_date_string(year, month_name, day))
    else:
        exit()

start()