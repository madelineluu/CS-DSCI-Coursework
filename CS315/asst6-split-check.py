import sys

"""
Devise dynamic programming solution for the problem:
    There is a string of characters which might have been a sequence of 
    words with all the spaces removed, and we want to find a way, if any, 
    in which to insert spaces that separate valid English words.

Subproblem: split(i) - true if there is a sequence of valid words
    * Implement function dict(w) to look up provided word in the dictionary
"""

def create_dict(dict_file = "diction10k.txt"):
    """
    Create dict as set from file.

    Input: dict_file (string/path)
    Output: dict (set)
    """
    dict = set()

    with open(dict_file, 'r') as file:
        for line in file:
            dict.add(line.strip())
    return dict


def split_check(input_file):
    """
    Read input file and return valid words from dict

    Input: input_file (string/path)
    Output: none, print output
    """
    # Read input file & create dict
    with open(input_file, 'r') as file:
        input = file.read().strip()
    
    dict = create_dict()
    n = len(input)

    # Initialize dp array to store valid split locations
    dp = [-1] * (n + 1)     # -1 means no split found
    dp[n] = n               # base case: end of string

    
    # Fill dp array from end to start
    for i in range(n-1, -1, -1):
        # Search from i+1 to end of string
        for j in range(i+1, n+1):
            # Subproblem: split(i) = true  if i == n + 1
            #             split(i) = any[ dict(i…j) and split(j+1) ] for i ≤ j ≤ n
            if input[i:j] in dict and dp[j] != -1:
                dp[i] = j        # Found valid split & break
                break

    # If split, print results
    if dp[0] == -1:
        print("No valid split found.")
    else:
        i = 0
        result = []
        while i < n:
            j = dp[i]
            word = input[i:j]
            result.append(word)
            i = j
        print("Split words:", " ".join(result))


if __name__ == '__main__':
    # Ensure correct usage, file path input as arg
    if len(sys.argv) != 2:
        print("Usage: python asst6-split-check.py <inputfile>")
    else:
        split_check(sys.argv[1])