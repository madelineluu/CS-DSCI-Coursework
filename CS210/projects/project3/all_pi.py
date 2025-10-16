# CS 210 Winter 2024 Proj 3 Combined Method
# Author: Madeline Luu
# Credits:
# Description: Call Archimedes, Wallis and Monte Carlo functions to 
#              compute and print input and values 

import math as m 
import random
from arch import pi_arch
from wallis import pi_wallis
from mc import pi_mc


def all_pi(err_tol: float) -> list:
    """
    (float) -> list

    Given an error tolerance between 0 and 1, compute and print the required 
    input parameters for each algorithm to satisfy the error tolerance.

    """

    a = 1
    b = 1
    c = 1

# use Archimedes function
    while True:

        if (m.pi - err_tol) <= pi_arch(a) <= (m.pi + err_tol):
            arch_input = a
            break
        else:
            a += 1
            

# use Wallis function
    while True:

        if (m.pi - err_tol) <= pi_wallis(b) <= (m.pi + err_tol):
            wallis_input = b
            break
        else:
            b += 1
            

# use Monte Carlo function
    while True:

        if (m.pi - err_tol) <= pi_mc(c) <= (m.pi + err_tol):
            mc_input = c
            break
        else:
            c += 1
            

    print("Archimedes: num_sides =", arch_input, "(Differs by", str(abs(m.pi - pi_arch(arch_input))) + ")")
    print("Wallis: num_pairs =", wallis_input, "(Differs by", str(abs(m.pi - pi_wallis(wallis_input))) + ")")
    print("Monte Carlo: num_darts =", mc_input, "(Differs by", str(abs(m.pi - pi_mc(mc_input))) + ")")

    parameters_list = [arch_input, wallis_input, mc_input]
    return parameters_list

