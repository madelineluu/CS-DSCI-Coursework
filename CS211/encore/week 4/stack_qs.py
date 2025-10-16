"""
Author: Jose Renteria
CS211 Class Encore

Reversing a string using a stack
Practice with stack data structure, understanding polymorphism

"""


from stack import Stack  # import double ended queue as a stack implementation


def reverse_string(string: str):
    st = Stack()
    for ch in string:
        st.append(ch)

    rev_str = ''
    while st.is_empty() == False:
        rev_str += st.pop()

    return rev_str

    # initialize an empty stack
    # iterate over every char in our input string
        # push the char onto our stack
    # create an empty string, this will be our reversed str

    # while the stack is non empty
        # pop what is on the stack
        # & accumulate it to our empty string

    # return new accumulated string

