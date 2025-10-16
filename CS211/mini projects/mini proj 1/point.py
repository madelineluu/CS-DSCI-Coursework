class Point:
    # An (x,y) coordinate pair

    def __init__(self, x, y):
        self.x = x      # Instance variables - they are part of the object
        self.y = y      # This is how to define these variables


    def move(self, dx, dy): 
        # (x,y).move(dx, dy) = (x+dx, y+dy)
        self.x += dx
        self.y += dy


    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"
    