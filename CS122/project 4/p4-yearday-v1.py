# CS 122 Fall 2023 Project 4 Year Day Version 1
# Author: Madeline Luu
# Partner: 
# Description: Use outline to code intitial solution to find Month, day, year given prompted inputs.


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


# 2. Prompt for user input of year. Set input to variable 'year' and convert to integer.

year = int(input("Enter year: "))


# 3. Check validity of year and return True/False. Print error if False and exit code.

if year > 0:
    pass
else:
    print("Year must be > 0")
    exit()


# 4. User input for day of year. Convert to int and set to variable 'day'.

day = int(input("Enter day of year: "))


# 5. Check validity of day and return True/False. Print error if False.

if day > 0:
    pass
else:
    print("Day of year must be > 0")
    exit()

if is_leap_year(year) == True:
    if day <= 366:
        pass
    else: 
        print("Day of year must be <= 366")
        exit()

if is_leap_year(year) == False:
    if day <= 365:
        pass
    else:
        print("Day of year must be <= 365")
        exit()


# 6. Output # of days in year given the year. 

if is_leap_year(year) == True:
    days_in_year = 366
else: 
    days_in_year = 365


# 7. Determine month of date given day of year. Use leap year function to account for leap years
    
if is_leap_year(year) == True:
    days_in_february = 29
else:
    days_in_february = 28

month = ""

if day <= 31:
    month = 1
elif day <= 31 + days_in_february:
    month = 2
elif day <= 31 + days_in_february + 31:
    month = 3
elif day <= 31 + days_in_february + 31 + 30:
    month = 4
elif day <= 31 + days_in_february + 31 + 30 + 31:
    month = 5
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30:
    month = 6
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31:
    month = 7
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31:
    month = 8
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30:
    month = 9
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31:
    month = 10
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30:
    month = 11
elif day <= 31 + days_in_february + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 31:
    month = 12
else:
    pass
    

# 8. Test if month is valid, 0 < month <= 12. Return True or False, with error output of "Month must be > 0" and "Month must be <= 12"

if month <= 0:
    print("Month must be > 0")
else:
    pass

if month > 12:
    print("Month must be <= 12")
else:
    pass


# 9. Translate numerical value of month to full name of month

x = ""

if month == 1:
    x = "January"
elif month == 2:
    x = "February"
elif month == 3:
    x = "March"
elif month == 4:
    x = "April"
elif month == 5:
    x = "May"
elif month == 6:
    x = "June"
elif month == 7:
    x = "July"
elif month == 8:
    x = "August"
elif month == 9:
    x = "September"
elif month == 10:
    x = "October"
elif month == 11:
    x = "November"
elif month == 12:
    x = "December"
else:
    x = "Invalid Month"


# 9. Find the # of days in the given month of the inputted year. 

if is_leap_year(year) == True:
        days_in_february = 29
else:
    days_in_february = 28

day_of_month = ""

if month == 1:
    day_of_month = day
elif month == 2:
    day_of_month = day - 31
elif month == 3:
    day_of_month = day - 31 - days_in_february
elif month == 4:
    day_of_month = day - 31 - days_in_february - 31
elif month == 5:
    day_of_month = day - 31 - days_in_february - 31 - 30
elif month == 6:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31
elif month == 7:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30
elif month == 8:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30 - 31
elif month == 9:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30
elif month == 10:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31
elif month == 11:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31 - 30
else:
    day_of_month = day - 31 - days_in_february - 31 - 30 - 31 - 30 - 31 - 30 - 31 - 30 - 31


# Verify that month, day and year are valid

if 0 < month <= 12 and 0 < day_of_month <= 31 and 0 < year:
    True
else:
    exit()

# Print final output
print(str(x) + " " + str(day_of_month) + ", " + str(year))

