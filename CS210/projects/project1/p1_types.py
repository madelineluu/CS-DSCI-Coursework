# CS 210 Winter 2024 Project 1 Part 2: Built-in Types
# Author: Madeline Luu
# Credits:
# Description: Show 5 examples of when algebraic properties do not apply to floating point numbers


"""# Example 1
a = 5.0
b = 0.5
c = 0.1

print(a*(b+c) == a*b + a*c)
"""

# Example 1
a = 0.1
b = 0.2
c = 0.3

print((a + b) + c == a + (b + c))  

# Example 2
print((a * b) * c == a * (b * c))

# Example 3
print((a + b == b + c) and (b + c == a + b))

# Example 4
print(a * b == 0.0)

# Example 5
print((a + b) - a == b)