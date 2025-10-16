# CS 122 Fall 2023 Lab 3 Circle
# Author: Madeline Luu
# Partner: 
# Description: Use Turtle to draw concentric circles

# Import Turtle graphics module and create a turtle for drawing
import turtle
t = turtle.Turtle ()

# Create function that moves Turtle to a point (x,y)
def move (t, x, y):
    """
    Move Turtle to x, y position
    """

    t.pu ()
    t.goto (x, y)
    t.pd ()

# Create draw_circle function using move function
def draw_circle (t, radius, x, y):
    """
    Draw a circle of length radius at position x, y 
    """
    move (t, x, y - radius)
    t.circle (radius)
"""
draw_circle(t, 50, 0, 0)
draw_circle(t, 75, 0, 0)
draw_circle(t, 100, 0, 0)

"""

#  Create a function that will draw n number of concentric circles at a starting x and y location
def draw_concentric_circles(t, n, radius, gap, x, y):

    """
    Create a function that will draw n number of circles, with an initial 
    size (radius), a specific gap between each circle, and a starting x and y location
    """
    for i in range(3):
        draw_circle(t, radius, 0, 0)
        radius = radius + gap

draw_concentric_circles(t, 3, 50, 25, 0, 0)
