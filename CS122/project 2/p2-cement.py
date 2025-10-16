# CS 122 Fall 2023 Project 2 Cement
# Author: Madeline Luu
# Partner: 
# Description: Create a function that calculates amount of cement needed

import math 

# Return cement amount in yards using cubic inches given thickness (t), width (w) and length (l) in inches
def calc_yards_cement (t, w, l):

    total_inches_in_cubic_yard = math.pow( 36, 3 )
    total_cubic_yards_in_slab = t * w * l

    result = round ( total_cubic_yards_in_slab / total_inches_in_cubic_yard, 2 )
    return result

# Test
# print (calc_yards_cement(4, 72, 120))

# Output (print) results of calculating yards given thickness (t), width (w) and length (l) in inches
def print_results (t, w, l):

    print ("A cement slab " + str(t) + "” thick, " + str(w) + "” wide and " + str(l) + "” long requires " + str(calc_yards_cement (t, w, l)) + " yards of cement")

# Test with given values 
print_results (4, 72, 120)
print_results (4, 120, 240)


# Resources
    # Concrete Calculator - How Many Yards? https://www.concretenetwork.com/concrete/howmuch/calculator.htm 
    # How To Calculate Cubic Yards Calculator https://www.todayshomeowner.com/cubic-yard-calculator/ 