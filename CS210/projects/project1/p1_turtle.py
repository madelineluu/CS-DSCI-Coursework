# CS 210 Winter 2024 Project 1 Part 3: Turtle Graphics
# Author: Madeline Luu
# Credits:
# Description: Use Turtle graphics method to draw a duck

import turtle as t

# Function moves cursor to x,y position
def move (t, x, y):
    """
    Move Turtle to x, y position
    """

    t.pu ()
    t.goto (x, y)
    t.pd ()


# Define draw_circle function using move function
def draw_circle(t, radius, x, y):
    """
    Draw a circle of length radius at position x, y 
    """
    move (t, x, y - radius)
    t.circle (radius)


# Define draw_oval function calling move function
def draw_oval(t, radius, x, y):
    """
    Draw a horizontal oval of given radius at position x, y
    """
    
    move (t, x, y)
    t.right(45)
    for loop in range(2):
        t.circle(radius,90)
        t.circle(radius/2,90)


# Define draw_line function
def draw_line(t, x, y, angle, length):
    """
    Draw line starting a position x, y set length at set angle. Starts/end with pen up

    """

    t.pu ()
    move (t, x, y)
    t.seth (angle)
    t.pd ()
    t.fd (length)
    t.pu ()


# Circle head
draw_circle(t, 25, 50, 50)


# Body
draw_oval(t, 50, -35, 0)


# Back legs and feet
draw_line(t, -15, -15, 270, 20)
draw_line(t, -15, -35, 0, 15)
draw_line(t, -15, -35, 30, 15)
draw_line(t, -15, -35, -30, 15)

# Front legs and feet
draw_line(t, 10, -15, 270, 20)
draw_line(t, 10, -35, 0, 15)
draw_line(t, 10, -35, 30, 15)
draw_line(t, 10, -35, -30, 15)


# Wing
draw_line(t, -45, 50, 330, 18)
draw_line(t, -45, 50, 290, 18)


# Face
draw_circle(t, 2, 60, 55)
draw_line(t, 85, 60, 180, 12)
draw_line(t, 85, 60, 225, 12)

draw_line(t, 85, 45, 180, 12)
draw_line(t, 85, 45, 135, 12)
