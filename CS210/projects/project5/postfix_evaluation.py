# CS 210 Winter 2024 Proj 5 Post-fix Evaluation
# Author: Madeline Luu
# Credits:
# Description: Create algorithm computing expressions using post-fix evaluation


# is_operand and is_operator functions
# def is_operand(operand:str) -> bool:

#     if str(operand).isdigit() == True:
#         return True
#     else:
#         return False

# def is_operand(operand:str) -> bool:

#     if int(float(operand)) == float(operand):      # account for floats like 1.0, 2.0
#         return True
#     elif operand.isdigit():
#         return True
#     else:
#         return False
    
def is_operand(operand: str) -> bool:
    try:
        # Attempt to convert the operand to a float
        float_value = float(operand)

        # Check if the float value is equal to its integer equivalent
        if int(float_value) == float_value:  # account for floats like 1.0, 2.0
            return True
        elif operand.isdigit():
            return True
        else:
            return False
    except ValueError:
        # Handle the ValueError exception raised if the operand cannot be converted to a float
        return False

    
def is_operator(operator:str) -> bool:
    if operator in ['+', '-', '*', '/']:
        return True
    else:
        return False


# function defined to apply operator to 2 operands
def apply_operator(op:str, oper_1:float, oper_2:float) -> float:
    if is_operator(op) and is_operand(oper_1) and is_operand(oper_2) == True:
        return eval(str(oper_1) + op + str(oper_2))
    else:
        return "error on postfix expression"
    

# post-fix evaluaton function (use list to store as stack!)
def eval_postfix(expr_str:str) -> float:
    stack = []
    
    expr_str = expr_str.split(" ")              # remove spaces from input and make into list
        
    for ch in expr_str:
        if is_operator(ch):                   # if it's an operator, evaluate the expression
            if len(stack) < 2:
                return "error on postfix expression"
            else:
                oper_2 = stack.pop()            # pop last 2 digits from stack and store
                oper_1 = stack.pop()
                result = apply_operator(ch, oper_1, oper_2)
                stack.append(result)            # push result onto stack                     
        elif is_operand(ch):               # if it's a digit, push onto the stack
            stack.append(ch)
        else:
            return "error on postfix expression"
        
    if len(stack) == 1:                         # check that there is a single final value
        return float(stack[0])
    else:
        return "error on postfix expression"





if __name__ == '__main__':
    print(eval_postfix("3 4 +"))
    print(eval_postfix("3 4 + 7 *"))
    print(eval_postfix("3 3.5 4 + 7 * /"))
