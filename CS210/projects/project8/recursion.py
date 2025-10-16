"""
Project 8 solution
Author: Madeline Luu
Date: 
"""

def count_smaller(lst: list, item: int) -> int:
    if len(lst) == 0:       # base case
        return 0
    if lst[0] < item:
        return 1 + count_smaller(lst[1:], item)
    else:
        return count_smaller(lst[1:], item)


def is_palindrome(s: str) -> bool:
    if len(s) <= 1:         # base case
        return True
    if s[0] == s[-1]:
        return is_palindrome(s[1:-1])
    else:
        return False
    

def avg_word_length(lst: list, length:int=0, count:int=0) -> float:
    if len(lst) == 0:       # base case
        return length/count
    if isinstance(lst[0], str):
        return round(avg_word_length(lst[1:], length + len(lst[0]), count + 1), 1)
    else:
        return avg_word_length(lst[1:], length, count)
    


def flatten(a_list:list) -> list:
    if len(a_list) == 0:    # base case
        return []
    if isinstance(a_list[0], list):
        return flatten(a_list[0]) + flatten(a_list[1:])
    else:
        return [a_list[0]] + flatten(a_list[1:]) 
