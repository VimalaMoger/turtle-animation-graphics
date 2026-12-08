import random
from turtle import Turtle
from constants import BALL_POSITION, INITIAL_SPEED


class Ball(Turtle):
    """Represent the game ball, handling its movement, wall/paddle bounces, and resets."""

    def __init__(self):
        """Initialize the ball's shape, color, pen state, and starting position."""
        super().__init__()
        self.shape("circle")
        self.color("green")
        self.penup()
        self.initial_speed = INITIAL_SPEED
        self.move_speed = self.initial_speed
        self.set_position()

    def set_position(self):
        """Place the ball at its defined starting coordinates."""
        self.goto(BALL_POSITION)

    def throw_ball(self):
        """Launch the ball at a random initial angle toward either side of the screen."""
        angle = random.randint(-45, 45)
        if random.choice([True, False]):
            angle += 180
        self.setheading(angle)

    def move_forward(self):
        """Advance the ball forward along its current heading."""
        self.forward(self.move_speed)

    def bounce_x(self):
        """Reverse the ball's horizontal direction upon hitting a paddle and speed up."""
        new_heading = 180 - self.heading()
        self.setheading(new_heading)
        self.move_speed += 1

    def bounce_y(self):
        """Reverse the ball's vertical direction upon hitting the top or bottom wall."""
        new_heading = 360 - self.heading()
        self.setheading(new_heading)

    def reset_position(self):
        """Return the ball to the center, reset its speed and reverse its horizontal direction for the next serve."""
        self.set_position()
        self.bounce_x()
        self.move_speed = self.initial_speed
