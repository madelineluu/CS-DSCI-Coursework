# CS 122 Fall 2023 Lab 8 Lists
# Author: Madeline Luu
# Partner: 
# Description: Create series of function to return stats on random number list


import random

def gen_random_integer_list(num, start_range = 1, end_range = 100, sort_list = 'N'):
   """
   Function: Generate random number list 

   """
   t = []                                   # Initialize empty list

   if num <= 0:                             # Verify valid integers inputted
      print('num must be > 0')
   elif not isinstance(num, int):
      print('num must be an integer')
   elif not isinstance(start_range, int) or not isinstance(end_range, int):
      print('start_range and end_range must be integers')
   else:
      for i in range(num):
         r = random.randint(start_range, end_range)
         t.append(r)

      if sort_list.upper() == 'Y':
         t.sort()

   return t

t = gen_random_integer_list(100)


# Return high score
def get_high_score(scores):
   if isinstance(scores, list) == False:
      print ("List argument expected")
      result = -1
   elif len(scores) == 0:
      result = 0
   else:
      scores1 = sorted(scores)
      result = scores1[-1]

      return result

def get_low_score(scores):
   if isinstance(scores, list) == False:
      print ("List argument expected")
      result = -1
   elif len(scores) == 0:
      result = 0
   else:
      scores1 = sorted(scores)
      result = scores1[0]

      return result


# print(get_high_score(t))
# print(get_low_score(t))


# Return mean score
def get_mean_score(scores):
   if isinstance(scores, list) == False:
      print ("List argument expected")
      result = -1
   elif len(scores) == 0:
      result = 0
   else:
      result = sum(scores) / len(scores)

      return result
   
# print(get_mean_score(t))


# Return median score
def get_median_score(scores):
    if isinstance(scores, list) == False:
      print ("List argument expected")
      result = -1
    elif len(scores) == 0:
      result = 0
    elif len(scores) == 1:
      result = scores[0]
    else:
        scores1 = sorted(scores)

        if len(scores) > 0 and len(scores) % 2 == 0:
           result = (scores[len(scores) // 2] + scores[len(scores) // 2 - 1]) / 2
        else:
           result = scores[len(scores) // 2]

    return result

# print(get_median_score([1, 2, 3, 4]))


# Count number of scores within each grade range
def count_range(scores, start, end):

    result = 0

    if isinstance(scores, list) == False:
        print ("List argument expected")
        result = -1
    elif isinstance(start, int) == False or isinstance(end, int) == False:
       print("start and end must be integers")
       result = -1
    elif start > end or start == end:
       print("start must be < end")
       result = -1
    elif len(scores) == 0:
       result = 0
    else:
       for i in scores:
          if start <= i <= end:
             result += 1
          else:
             pass
          
    return result

# print(count_range([1, 2, 3, 4, 5, 6], 2, 4))


# Call count_range function to print number of scores within letter grade ranges
def list_range(scores):
    print("A -", count_range(scores, 90, 100))
    print("B -", count_range(scores, 80, 89))
    print("C -", count_range(scores, 70, 79))
    print("D -", count_range(scores, 60, 69))
    print("F -", count_range(scores, 0, 59))

# list_range(t)