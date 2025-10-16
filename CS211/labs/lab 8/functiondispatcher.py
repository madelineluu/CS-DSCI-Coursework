"""
Lab 07 Functions as arguments
Harsha Siddagangaiah
"""
import math
from typing import List, Callable

def total_sum(list1: List[int]) -> int:
    return sum(list1)

def apply(fun: Callable[[int], int], list1: List[int]) -> List[int]:
    return [fun(x) for x in list1]

def square(list1: List[int]):
    return [x**2 for x in list1]

def magnitude(vector: List[int]) -> float:
    return math.sqrt(sum(x * x for x in vector))

dispatch_table = {
    1: total_sum,
    2: square,
    3: magnitude
}

class FunctionDispatcher:

    def __init__(self, dispatch_table: dict):
        self.dispatch_table = dispatch_table

    def process_command(self, key: int, list1: List[int]):
        if key in self.dispatch_table:
            func = self.dispatch_table[key]
            return func(list1)
        else:
            raise KeyError

if __name__ == '__main__':
    fd = FunctionDispatcher(dispatch_table)
    print(fd.process_command(1, [3, 4]))
    print(fd.process_command(2, [3, 4]))
    print(fd.process_command(3, [3, 4]))
