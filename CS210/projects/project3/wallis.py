# CS 210 Winter 2024 Proj 3 Wallis Method
# Author: Madeline Luu
# Credits:
# Description: Define Wallis function that estimates pi


def pi_wallis(num_pairs: int) -> float:
    """
    (int) -> float

    Given number of pairs, return estimation of pi.

    """

    acc = 1
    num = 2

    for i in range(num_pairs):
        left_term = num / (num - 1)
        right_term = num / (num + 1)
        acc = acc * left_term * right_term
        num += 2

    pi = acc * 2
    return pi

