# CS 122 Fall 2023 Lab 6 Grades
# Author: Madeline Luu
# Partner: 
# Description: Program that accepts integer test scores and outputs information about the scores


# Initialize variables
input_grades = True
count_grades = 0
total_score = 0
low_score = -1
high_score = -1

# Input grades

while input_grades == True:
    score = input("Enter score: ")

    # Something was entered, convert to integer
    if len(score) > 0:
        score = int(score)
        
        # Update variables
        input_grades = True
        count_grades += 1
        total_score += score

        if low_score == -1 or score < low_score:
            low_score = score
        else:
            pass

        if score > high_score:
            high_score = score
        else:
            pass

    # Nothing entered, finished entering grades
    else:
        input_grades = False


# Calculate average score 
# Output results
# Output "No scores entered" if no scores were entered

print("***Results***")
print("Count: " + str(count_grades))

if count_grades > 0:
    print("Average: " + str(total_score / count_grades))
else:
    print("No scores entered")

print("Low score: " + str(low_score)) 
print("High score: " + str(high_score))

