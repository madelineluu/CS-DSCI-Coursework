# CS 122 Fall 2023 Project 5 Guess
# Author: Madeline Luu
# Partner: 
# Description: Create "simple" guessing game prompting user for word and using letter 'guesses' to guess inputted word. 


# Initialize variables
input_guess = True
matched_guesses = ""
unmatched_guesses = ""
total_guesses = ""
count_guesses = 0
all_letters_guessed = False


# Input word
word = input("Enter a guess word (blank to quit): ")


# get_unique_letters function for letters in inputted word
def get_unique_letters(word):
        unique_letters = ""
        for letter in word:            
            if letter not in unique_letters:
                unique_letters += letter
        return unique_letters


while input_guess == True and all_letters_guessed == False:
    guess = input("Enter a guess letter (blank to quit): ")

    if len(guess) == 1:

        # letter found
        if guess in word and guess not in matched_guesses:
            print("\t> " + guess + " found")
            matched_guesses += guess
            total_guesses += guess
            count_guesses += 1
            print("\t> Guesses so far: " + matched_guesses + unmatched_guesses)

        # letter found and already guessed
        elif guess in word and guess in matched_guesses:
            print("\t> " + guess + " already guessed and found")
            count_guesses += 1
            print("\t> Guesses so far: " + matched_guesses + unmatched_guesses)

        # letter not found
        elif guess not in word and guess not in unmatched_guesses:
            print("\t> " + guess + " not found")
            unmatched_guesses += guess
            total_guesses += guess
            count_guesses += 1
            print("\t> Guesses so far: " + matched_guesses + unmatched_guesses)

        # letter not found and already guessed
        else:
            print("\t> " + guess + " already guessed and not found")
            count_guesses += 1
            print("\t> Guesses so far: " + matched_guesses + unmatched_guesses)


    elif len(guess) > 1:
        print("\t> Only enter a single letter")

    else:
        input_guess = False
        break


    # Check if all letters have been found and print "> All letters found" if all letters guessed
    unique_letters = get_unique_letters(word)

    if all(letter in total_guesses for letter in unique_letters):
            all_letters_guessed = True

    if all_letters_guessed:
        print("\t> All letters found")

# print results
print()
print("*** Results ***")
print("Word:\t\t " + word)
print("Matched:\t " + matched_guesses)
print("Unmatched:\t " + unmatched_guesses)
print("Guesses:\t " + str(count_guesses))