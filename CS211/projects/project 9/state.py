class State:
    def __init__(self, x=0, y=0, angle=0): 
        self.x = x
        self.y = y
        self.angle = angle 
    
    def __str__(self): 
        return f"({self.x}, {self.y}, {self.angle})"
    
    def __repr__(self): 
        return self.__str__()
    
    def set_state(self, t): 
        t.goto(self.x, self.y)
        t.setheading(self.angle)

class Stack:
    def __init__(self): 
        self.stack = []
    
    def push(self, item): 
        self.stack.append(item) 
    
    def pop(self): 
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self.stack.pop() 
    
    def is_empty(self): 
        return len(self.stack) == 0

