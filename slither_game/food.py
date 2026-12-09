import random
from turtle import Turtle


class Food(Turtle):
    """Represent the food item that spawns randomly on the screen."""

    def __init__(self):
        """Initialize the food and position it on the screen."""
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5) # scale = 10x10 pixels
        self.color("red")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        """Move the food to a new random coordinate"""
        x = random.randint(-280, 280)
        y = random.randint(-280, 250)
        self.goto(x, y)




