import turtle as t
from state import Stack
from state import State

class LSystem: 
    """ 
    Represents an L-system with its axiom, rules, rewriting,  
    and drawing methods. 
    """ 
    def __init__(self, axiom, rules, angle, step, n=3, 
                 starting_pos=(-200, 0), starting_angle=0, color="pink"): 
        self.axiom = axiom
        self.rules = rules
        self.angle = angle
        self.step = step
        self.n = n
        self.starting_pos = starting_pos
        self.starting_angle = starting_angle
        self.color = color
        self.commands = axiom

    def iterate(self):
        current_string = self.axiom
        for _ in range(self.n):
            new_string = ''
            for ch in current_string:
                new_string += self.rules.get(ch, ch)
            current_string = new_string
        self.commands = current_string

    def draw(self):
        t.penup()
        t.goto(self.starting_pos)
        t.setheading(self.starting_angle)
        t.color(self.color)
        t.pendown()

        state_stack = Stack() 
        
        for command in self.commands:
            if command == 'F':
                t.pendown()
                t.forward(self.step)
                t.penup()
            elif command == 'f':
                t.penup()
                t.forward(self.step)
            elif command == '+':
                t.left(self.angle)
            elif command == '-':
                t.right(self.angle)
            elif command == '[':
                state_stack.push(State(t.xcor(), t.ycor(), t.heading()))
            elif command == ']':
                state = state_stack.pop()
                state.set_state(t)
            else:
                pass                

        t.exitonclick()

    def plot(self):
        self.iterate()
        self.draw()


# Test
ls1 = LSystem(axiom="-L", 
    rules={"L": "LF+RFR+FL-F-LFLFL-FRFR+", "R": "-LFLF+RFRFR+F+RF-LFL-FR"}, 
    angle=90, step=10, )


ls1.plot()