# CS 122 Fall 2023 Project 3 Reverse String
# Author: Madeline Luu
# Partner: 
# Description: Use for loop and concatenation to write function that reverses strings

def reverse(input):
    """
    Function that reverses string, using for loop and concatentation

Using for loop starting at the -1 position of the string, taking increments 
for every -1 position until the beginning of the string.

Args:
   string (str): original string input to be reversed

Returns:
   Original string reversed in backward order
"""
    reversed_string = ""

    for i in range(len(input)-1, -1, -1):

        reversed_string += input[i]
    
    return reversed_string

print ("Original: When in the Course of human events")
print("Reversed:", reverse("When in the Course of human events"))
