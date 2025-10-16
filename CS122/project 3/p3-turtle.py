# CS 122 Fall 2023 Project 3 Turtle
# Author: Madeline Luu
# Partner: 
# Description: Create a function that prints radial lines using Turtle graphics

import turtle 
t = turtle.Turtle()

def draw_line(t, x, y, angle, length):
    """
    Draw line starting a position x, y set length at set angle

    Begin function with pen up, setting initial position (x,y). Put pen down and 
    turn to set angle, then draw line for set length. End with pen up.

    Args: 
    t (Turtle): Drawing Turtle 
    x (int/float): starting at x position
    y (int/float): starting at y position
    angle (int/float): drawing line at set angle from initial position
    length (int/float): length for line drawn

    Returns:
    none
    """

    t.pu ()
    t.setx (x)
    t.sety (y)
    t.seth (angle)
    t.pd ()
    t.fd (length)
    t.pu ()

# draw_line(t, 50, 50, 0, 50)
# draw_line(t, -50, -50, 135, 75)
# draw_line(t, 100, -100, 270, 100)


def draw_radial_lines(t, x, y, length, num_lines):
    """
    Function uses for loop and calls draw_line to draw radial lines 

    Set variable angle using num_lines input. Use for loop to draw repeating 
    radial lines counterclockwise beginning at position (x,y) at set length.
    Adjust for loop function to account for increased angle for each run.

    Args:
    t (Turtle): Drawing Turtle 
    x (int/float): starting at x position
    y (int/float): starting at y position
    length (int/float): length for line drawn
    num_lines (int/float): number of lines to be drawn, used to calculate angle

    Returns:
    none

    """
    angle = 360 / num_lines

    for i in range(num_lines):
        draw_line(t, x, y, angle * i, length)

# draw_radial_lines(t, -50, -50, 10, 4)
# draw_radial_lines(t, -50, 50, 20, 8)
# draw_radial_lines(t, 50, -50, 40, 16)
# draw_radial_lines(t, 50, 50, 80, 20)


def draw_radials_in_quadrants(t, length, num_lines):
    """
    Function will draw the same radial in all four quadrants 

    Function calls back to draw_radial_lines and draw_line functions. Separate 
    each radial in each quadrant from other quadrants using twice the input length.

    Args:
    t (Turtle): Drawing Turtle
    length (int/float): used for line length & x,y position
    num_lines (int/float): number of lines to be drawn, used to calculate angle

    Returns:
    none
    
    """
    draw_radial_lines(t, length, length, length, num_lines)
    draw_radial_lines(t, -length, length, length, num_lines)
    draw_radial_lines(t, -length, -length, length, num_lines)
    draw_radial_lines(t, length, -length, length, num_lines)

draw_radials_in_quadrants(t, 25, 3)
draw_radials_in_quadrants(t, 50, 9)
