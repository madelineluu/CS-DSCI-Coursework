# CS 122 Fall 2023 Lab 7 Stats
# Author: Madeline Luu
# Partner: 
# Description: Program will loop over the input file and update information about the file.


# Initialize variables

count = 0
short_word = "a"
long_word = ""
palindrome_count = 0
count_A = 0
count_B = 0
count_C = 0
count_D = 0
count_E = 0
count_F = 0
count_G = 0
count_H = 0
count_I = 0
count_J = 0
count_K = 0
count_L = 0
count_M = 0
count_N = 0
count_O = 0
count_P = 0
count_Q = 0
count_R = 0
count_S = 0
count_T = 0
count_U = 0
count_V = 0
count_W = 0
count_X = 0
count_Y = 0
count_Z = 0
count_other = 0


def is_palindrome(line):
    return line == line[::-1]

def letter_percent(letter_count):
    percent = letter_count * 100 / count
    percent = round(percent, 2)
    return percent

fin = open("words_alpha.txt")

for line in fin:
        line = line.strip()     # Remove white space from file lines
        line = line.lower()     # Convert all to lowercase
        count += 1              # Count lines

        if len(line) < len(short_word):      # Longest word
            short_word = line
        else:
                pass
        
        if len(line) > len(long_word):      # Longest word
            long_word = line
        else:
            pass

        if is_palindrome(line) == True:     # Palindrome count
            palindrome_count += 1
        else:
            pass
        
        palindrome_percent = round((palindrome_count * 100 / count), 2)


# First letter counts 
        line = line.upper()
        if line[0] == "A":
            count_A += 1
        elif line[0] == "B":
            count_B += 1
        elif line[0] == "C":
            count_C += 1
        elif line[0] == "D":
            count_D += 1
        elif line[0] == "E":
            count_E += 1
        elif line[0] == "F":
            count_F += 1
        elif line[0] == "G":
            count_G += 1
        elif line[0] == "H":
            count_H += 1
        elif line[0] == "I":
            count_I += 1
        elif line[0] == "J":
            count_J += 1
        elif line[0] == "K":
            count_K += 1
        elif line[0] == "L":
            count_L += 1
        elif line[0] == "M":
            count_M += 1
        elif line[0] == "N":
            count_N += 1
        elif line[0] == "O":
            count_O += 1
        elif line[0] == "P":
            count_P += 1
        elif line[0] == "Q":
            count_Q += 1
        elif line[0] == "R":
            count_R += 1
        elif line[0] == "S":
            count_S += 1
        elif line[0] == "T":
            count_T += 1
        elif line[0] == "U":
            count_U += 1
        elif line[0] == "V":
            count_V += 1
        elif line[0] == "W":
            count_W += 1
        elif line[0] == "X":
            count_X += 1
        elif line[0] == "Y":
            count_Y += 1
        elif line[0] == "Z":
            count_Z += 1
        else:
            count_other += 1



# Print results
print("Count: " + str(count))
print("Longest word is " + long_word + " (" + str(len(long_word)) + ")")
print("Shortest word is " + short_word + " (" + str(len(short_word)) + ")")
print("Palindromes: " + str(palindrome_count) + " (" + str(palindrome_percent) + "%)")
print("First letter counts")  
print("A: " + str(count_A) + " (" + str(letter_percent(count_A)) + "%)")  
print("B: " + str(count_B) + " (" + str(letter_percent(count_B)) + "%)")
print("C: " + str(count_C) + " (" + str(letter_percent(count_C)) + "%)")
print("D: " + str(count_D) + " (" + str(letter_percent(count_D)) + "%)")
print("E: " + str(count_E) + " (" + str(letter_percent(count_E)) + "%)")
print("F: " + str(count_F) + " (" + str(letter_percent(count_F)) + "%)")
print("G: " + str(count_G) + " (" + str(letter_percent(count_G)) + "%)")
print("H: " + str(count_H) + " (" + str(letter_percent(count_H)) + "%)")
print("I: " + str(count_I) + " (" + str(letter_percent(count_I)) + "%)")
print("J: " + str(count_J) + " (" + str(letter_percent(count_J)) + "%)")
print("K: " + str(count_K) + " (" + str(letter_percent(count_K)) + "%)")
print("L: " + str(count_L) + " (" + str(letter_percent(count_L)) + "%)")
print("M: " + str(count_M) + " (" + str(letter_percent(count_M)) + "%)")
print("N: " + str(count_N) + " (" + str(letter_percent(count_N)) + "%)")
print("O: " + str(count_O) + " (" + str(letter_percent(count_O)) + "%)")
print("P: " + str(count_P) + " (" + str(letter_percent(count_P)) + "%)")
print("Q: " + str(count_Q) + " (" + str(letter_percent(count_Q)) + "%)")
print("R: " + str(count_R) + " (" + str(letter_percent(count_R)) + "%)")
print("S: " + str(count_S) + " (" + str(letter_percent(count_S)) + "%)")
print("T: " + str(count_T) + " (" + str(letter_percent(count_T)) + "%)")
print("U: " + str(count_U) + " (" + str(letter_percent(count_U)) + "%)")
print("V: " + str(count_V) + " (" + str(letter_percent(count_V)) + "%)")
print("W: " + str(count_W) + " (" + str(letter_percent(count_W)) + "%)")
print("X: " + str(count_X) + " (" + str(letter_percent(count_X)) + "%)")
print("Y: " + str(count_Y) + " (" + str(letter_percent(count_Y)) + "%)")
print("Z: " + str(count_Z) + " (" + str(letter_percent(count_Z)) + "%)")
print("Other: " + str(count_other) + " (" + str(letter_percent(count_other)) + "%)")

fin.close()