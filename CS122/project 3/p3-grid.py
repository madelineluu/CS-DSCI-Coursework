# CS 122 Fall 2023 Project 3 Grid
# Author: Madeline Luu
# Partner: 
# Description: Create void function that prints grids of numbers


def draw_grid(integer):

    """
    Function that prints square grid of numbers, with n length/width using for loop 

    A void function that accepts a single integer, and will print a grid of numbers. 
    Use 2 for loop functions, printing with a space in between numbers and breaks after each line.
    for every -1 position until the beginning of the string.

Args:
   integer (int): number of rows & columns to be printed

Returns:
   Square grid of numbers with input dimensions
    """
    # for loop printing row of numbers

    for i in range(1, integer + 1):
    
        for j in range(1, integer + 1):
            print(j, end=" ")
            # Prevents line break and prints output in singular line 
    
        print( )
        # Adds line break after each cycle

# Test
draw_grid(3)
draw_grid(6)
draw_grid(10)