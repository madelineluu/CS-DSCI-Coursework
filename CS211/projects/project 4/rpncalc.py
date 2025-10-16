"""Reverse Polish Notation calculator.

"""

from expr import *
from typing import List
import regex as re

def is_binop(op: str) -> bool:
    """Check if the given string is a binary operator."""
    binops = {'+', '-', '*', '/'} 
    return op in binops

def is_unop(op: str) -> bool:
    """Check if the given string is a unary operator."""
    unops = {'~', '@'} 
    return op in unops

def is_var(op: str) -> bool:
    """Check if the given string is a variable."""
    return bool(re.match(r'^[a-zA-Z][a-zA-Z0-9]*$', op)) # Use Regex

def binop_class(op:str)->"BinOp":
    binops_dict = {'+': Plus, '-': Minus, '*': Times, '/': Div}
    return binops_dict[op]

def unop_class(op:str)->"UnOp":
    unops_dict = {'~': Neg, '@': Abs}
    return unops_dict[op]

def rpn_parse(text: str) -> List[Expr]:
    """Parse text in reverse Polish notation
    into a list of expressions (exactly one if
    the expression is balanced).
    Example:
        rpn_parse("5 3 + 4 *")
          => [ Times(Plus(IntConst(5), IntConst(3)), IntConst(4))))]
    """
    tokens = text.split()
    stack = []
    
    for token in tokens:
        if is_binop(token):
            right = stack.pop()
            left = stack.pop()
            stack.append(binop_class(token)(left, right))
        elif is_unop(token):
            operand = stack.pop()
            stack.append(unop_class(token)(operand))
        elif is_var(token):
            variable = Var(token)
            stack.append(variable)
        elif token == '=':
            variable = stack.pop()
            value = stack.pop()
            stack.append(Assign(variable, value))
        else:
            stack.append(IntConst(int(token)))

    return stack

def calc(text: str):
    """Read and evaluate a single line formula."""
    result_list = rpn_parse(text)

    assert len(result_list) == 1
    return result_list[0].eval()

# def calc(text: str) -> str:
#     """Read and evaluate a single line formula."""
#     result_list = rpn_parse(text)

#     # Construct the output string
#     output = ""
#     for expr in result_list:
#         if isinstance(expr, Assign):
#             output += f"({expr.left} = {expr.right.eval().value}) => {expr.right.eval().value}\n"
#         else:
#             output += f"{expr.eval().value}\n"

#     # Add the final message
#     output += "Bye! Thanks for the math!"

#     return output


def rpn_calc():
    while True:
        input_exp = str(input("Expression (return to quit:)"))

        if len(input_exp) == 0:
            break

        print(calc(input_exp))


if __name__ == "__main__":
    """RPN Calculator as main program"""
    rpn_calc()
