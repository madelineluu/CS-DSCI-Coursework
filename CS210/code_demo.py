
def longest_string(a_list: list) -> str:
    """
    Returns longest string from list of strings
    """

    longest_string = ''
    
    for item in a_list:
        if len(item) > len(longest_string):
            longest_string = item

    return longest_string


my_list = ["red","pink", "white", "green", "orange", "lime"]

print(longest_string(my_list))