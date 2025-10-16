import turtle as t
import random
from state import State
from state import Stack

random.seed(42)

class LSystem:
    """
    Represents a stochastic L-system with its axiom, rules, rewriting,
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
                if ch in self.rules:
                    rule = self.rules[ch]
                    if isinstance(rule, list):
                        new_string += self.choose_stochastic_rule(rule)
                    else:
                        new_string += rule
                else:
                    new_string += ch
            current_string = new_string
        self.commands = current_string

    def choose_stochastic_rule(self, rule_list):
        rand_val = random.random()
        cumulative_probability = 0.0
        for (probability, rule) in rule_list:
            cumulative_probability += probability
            if rand_val < cumulative_probability:
                return rule
        return rule_list[-1][1]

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


nd_ls_1 = LSystem(axiom="F", rules={"F": [(.33, "F[+F]F[-F]F"), (.33, "F[+F]F"), (.33, "F[-F]F")]}, 
    angle=90, step=10 ) 

nd_ls_1.plot()