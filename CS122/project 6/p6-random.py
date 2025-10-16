# CS 122 Fall 2023 Project 6 Random
# Author: Madeline Luu
# Partner: 
# Description: Read text file of random numbers and output related stats


# Import modules
from p6_shared import pad_left, pad_right
import os

# Intitialize variables
line_count = 0
comment_count = 0
num_total = 0

label_spacing = 10
num_spacing = 10


# Call for input in while loop
while True:

    filename = input("Enter filename (blank to exit): ")
    filename = filename.strip()

    if len(filename) > 0 and os.path.exists(filename) == True:
            
        # Read through file
        fin = open(filename)

        for line in fin:
            line = line.strip()
            line = line.lower()

            if line[0] == "#":
                comment_count += 1
            else:     
                line_count += 1
                line = int(line)
                num_total += line
            
        avg = round(num_total / line_count, 2)

        fin.close()

        print(pad_right("Count: ", len("Comment: ") - len("Count: "), " ") + pad_left(str(line_count), num_spacing, " "))
        print(pad_right("Comment: ", len("Comment: ") - len("Comment: "), " ") + pad_left(str(comment_count), num_spacing, " "))
        print(pad_right("Total: ", len("Comment: ") - len("Total: "), " ") + pad_left(str(num_total), num_spacing, " "))
        print(pad_right("Average: ", len("Comment: ") - len("Average: "), " ") + pad_left(str(avg), num_spacing, " "))

    elif len(filename) > 0 and os.path.exists(filename) == False:
        print("Invalid filename: " + filename)

    else:
        break