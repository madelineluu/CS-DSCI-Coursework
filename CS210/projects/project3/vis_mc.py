# CS 210 Winter 2024 Proj 3 Monte Carlo Visualization
# Author: Madeline Luu
# Credits:
# Description: Use Turtle to illustrate Monte Carlo method

import turtle as t
import math as m
import random

def mc_vis(num_darts: int):

    """
    (int) -> Turtle drawing

    Given number of darts, use Turtle to illustrate Monte Carlo method

    """

    # Set up screen and plane
    wn = t.Screen()
    wn.setworldcoordinates(-2, -2, 2, 2)
    t.speed('fastest')

    t.up()
    t.goto(-1, 0)
    t.down()
    t.goto(1, 0)

    t.up()
    t.goto(0, 1)
    t.down()
    t.goto(0, -1)
    t.up()


    # Drawing the darts

    for i in range(num_darts):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        d = m.sqrt(x**2 + y**2) # Compute distance from (0,0)
        if d <= 1:
            t.color("blue")
        else:
            t.color("red")

        t.goto(x,y)
        t.dot()
    
    wn.exitonclick()

# mc_vis(1000)