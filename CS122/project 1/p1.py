# CS 123 Fall 2023 Project 1 
# Author: Madeline Luu
# Credit:  
# Description: Introduction to programming problem set uses Python numeric data types and 
# operations to solve a variety of small problems. 

#
# Question 1

print("Question 1")
print("------------------------------------------")

# Calculate the number of watermelons given 70 children at 3 slices,
# 80 adults at 2 slices, 14 slices per watermelon, add 25% extra, rounding up.

# Initialize variables with values
import math

children = 70
adults = 80
slices_per_child = 3
slices_per_adult = 2
extra = 0.25
slices_per_watermelon = 14

# Calculate total number of watermelon slices and display number of slices
total_slices = (children * slices_per_child) + (adults * slices_per_adult)
print("Total slices:", total_slices)

# Add extra amount and display number of slices
total_slices = total_slices + (total_slices * extra)
print("Total slices (including extra):", total_slices)

# Calculate number of watermelons and display number of watermelons
watermelons = total_slices / slices_per_watermelon
print("Total watermelons: ", watermelons)

# Round the number of watermelons up and display number of watermelons
watermelons = math.ceil(watermelons)
print("Total watermelons (rounded up): ", watermelons)

#
# Question 2
#

print()
print("Question 2")
print("------------------------------------------")

# Calculate total number of trips given 50, 100, 200 or 500 daily steps, 14
# steps per floor, and down and back up the stairs as one trip. Re-use the
# step variable. Round the number of trips up to the nearest whole integer.
# Recommended variable names: steps_per_floor, target_steps, trips

# Initialize variables
import math

floors = 4
steps_per_floor = 14
steps_per_trip = steps_per_floor * floors * 2
target_steps = 50
trips = math.ceil(target_steps / steps_per_floor)

# Calculate 50 steps and display number of trips
trips = math.ceil(target_steps / steps_per_trip)
print ("Trips for 50 steps: ", trips)

# Calculate 100 steps and display number of trips
target_steps = 100
trips = math.ceil(target_steps / steps_per_trip)
print ("Trips for 100 steps: ", trips)

# Calculate 200 steps and display number of trips
target_steps = 200
trips = math.ceil(target_steps / steps_per_trip)
print ("Trips for 200 steps: ", trips)

# Calculate 500 steps and display number of trips
target_steps = 500
trips = math.ceil(target_steps / steps_per_trip)
print ("Trips for 500 steps ", trips)

#
# Question 3
#

print()
print("Question 3")
print("------------------------------------------")

# Calculate total distance walked per week given a pivot radius of 200 feet,
# six pivots, two inspections per day, and working five days a week. Round
# all results to two decimal places. Use 3.14, or math.pi, for the circumference
# equation calculation.

import math

# Initialize variables
pivot_radius = 200
total_pivot_systems = 6
inspections_per_day = 2
days_of_work = 5
feet_per_mile = 5280

# Calculate circumference of one pivot
pivot_circumfrence = 2 * pivot_radius * math.pi

# Calculate and display total distance walked (feet and miles)
weekly_distance = round(pivot_circumfrence * total_pivot_systems * inspections_per_day * days_of_work, 2)
print ("Weekly distance (feet): ", weekly_distance)

weekly_distance = round(weekly_distance / feet_per_mile, 2)
print ("Weekly distance (miles): ", weekly_distance)