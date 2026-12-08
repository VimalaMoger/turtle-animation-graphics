from turtle import Turtle
from constants import Y_PADDLE_SLIDE_OFF

class Paddle(Turtle):
    """Represent a player paddle that slides vertically on the left or right side of the screen."""

    def __init__(self):
        """Initialize the paddle's shape, color, dimensions, pen state, and animation speed."""
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.penup()
        self.speed("fastest")

    def set_paddle_position(self, position):
        """Move the paddle to the specified (x, y) starting coordinates."""
        self.goto(position)

    def move_up(self, distance):
        """Move the paddle upward by the given distance within the top screen boundary."""
        new_y = self.ycor() + distance
        if new_y < Y_PADDLE_SLIDE_OFF:
            self.goto(self.xcor(), new_y)

    def move_down(self, distance):
        """Move the paddle downward by the given distance within the bottom screen boundary."""
        new_y = self.ycor() - distance
        if new_y > -Y_PADDLE_SLIDE_OFF:
            self.goto(self.xcor(), new_y)

