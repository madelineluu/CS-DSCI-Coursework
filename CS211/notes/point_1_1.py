class Point:
    # to create an object
    # An (x,y) coordinate pair

    def _init_(self, x, y):
        self.x = x      # Instance variables - they are part of the object
        self.y = y      # This is how to define these variables

    def move(self, d): 
        # (x,y).move(dx, dy) = (x+dx, y+dy)
        x = self.x + d.x
        y = self.y + d.y
        return Point(x, y)  # this method returns a Point object
    
    def __str__(self) -> str:
        # dunder = double underscore
        return f"({self.x}, {self.y})"
    
    
    

if __name__ == '__main__':
    p = Point(3,4)      # 3 will be assigned to self.x, 4 will be assigned to self.y
    v = Point(5,6)
    m = p.move(v)
    print(f"{p} + {v} = {m}")
    print(m.x, m.y)     # prints the attributes of the object of the new point made



    p = Point(3,4)
    p.move_to(5,6)
    print(f"p = {p}")

    