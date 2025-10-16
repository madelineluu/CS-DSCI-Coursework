# CS 122 Fall 2023 Lab 2 Challenge
# Author: Madeline Luu
# Partner: 
# Description: Create a function that calculates time of light travel


# Problem: Calculate the average amount of time in seconds light 
# will take to reach the surface of the Earth and Jupiter. We will 
# use average distances in our calculations.


# Initialize variables
light_speed_mps = 186282

# Define function that accepts num for avg light travel calculation
def avg_light_travel_seconds (distance_miles):

    # Divide average distance to object by speed of light
    result = round(distance_miles / light_speed_mps, 2)

    # Return the result 
    return result


# Define function that prints output 
def print_results (planetary_object, time_to_object):

    # Concatenate print statements with time of travel
    result = print("Light travels from the sun to " + str(planetary_object) + " an average of " + str(time_to_object) + " seconds.")

    # Return result
    return result

# Test
print_results ("the Earth", str(avg_light_travel_seconds (93000000)))
print_results ("Jupiter", str(avg_light_travel_seconds (484000000)))