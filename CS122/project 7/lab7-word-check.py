# CS 122 Fall 2023 Lab 7 Word Check
# Author: Madeline Luu
# Partner: 
# Description: Program will prompt the user for input and search through the list of words and check if found.


while True:
    word_found = False

    word = input("Enter a search word (blank to exit): ")
    word = word.strip()             # Remove white space

    if len(word) == 0:
        break
    else:
        fin = open("words_alpha.txt")
        for line in fin:
            line = line.strip()     # Remove white space from file lines

            if word.upper() == line.upper():        # Test in same case
                word_found = True
                break


    fin.close()

    if word_found:
      print("Word " + word + " found")
    else:
      print("Word " + word + " not found")



