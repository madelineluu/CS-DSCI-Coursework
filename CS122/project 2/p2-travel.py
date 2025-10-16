# CS 122 Fall 2023 Project 2 Travel
# Author: Madeline Luu
# Partner: 
# Description: Create a function that calculates travel time for different driving speeds

import math 

# Calculate travel time in minutes given the distance in miles and the speed in mph
def calc_travel_time ( distance, speed ):

    result = distance * 60 / speed
    return result

# Test function
# print (calc_travel_time(90, 55))

# Output the travel time hours, minutes and seconds given distance and speed
def print_travel_time ( distance, speed ):

    hours = int (calc_travel_time ( distance, speed ) // 60)
    minutes = int (calc_travel_time ( distance, speed ) % 60)
    seconds = round ((calc_travel_time ( distance, speed ) % 1) * 60)

    result = print ("To travel " + str(distance) + " miles at " + str(speed) + " MPH will take " + str(hours) + " hr, " + str(minutes) + " min and " + str(seconds) + " sec")

# Test with given values
print_travel_time ( 90, 55 )
print_travel_time ( 90, 70 )
print_travel_time ( 10, 25 )
print_travel_time ( 10, 35 )


# Resources 
    # Speed Distance Time Calculator https://www.calculatorsoup.com/calculators/math/speed-distance-time-calculator.php