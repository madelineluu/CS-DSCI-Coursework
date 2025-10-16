# CS 122 Fall 2023 Project 6 Shared
# Author: Madeline Luu
# Partner: 
# Description: Create formatting functions

direction = "left"

def pad_string(data, size, direction, pad_character):
    if direction == "left" or direction == "Left":
        result = size * pad_character + data

    if direction == "right" or direction == "Right":
        result = data + size * pad_character

    return result


def pad_left(data, size, pad_character):
    result = pad_string(data, size, "left", pad_character)

    return result

def pad_right(data, size, pad_character):
    result = pad_string(data, size, "right", pad_character)

    return result


# print(pad_string("abc", 10, "right", " "))
# print(pad_right("abc", 10, " "))

