import time
import turtle
from slither_game.constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, MOVE_DISTANCE,
    UP, DOWN, LEFT, RIGHT, START_POINT, X_LIMIT, Y_LIMIT, DELAY
)
from slither_game.scoreboard import ScoreBoard
from slither_game.food import Food


class Slither:
    """Manage the snake entity, movement, screen wrapping, and collision logic."""

    def __init__(self):
        """Initialize the game screen, starting snake segments, scoreboard, and food."""
        self._segments = []
        self.screen = turtle.Screen()
        self.setup_screen()             # Set up window dimensions, black bg, and tracer(0)
        self.draw_three_circle()
        self.scoreboard = ScoreBoard()  #  ScoreBoard class object initialization
        self.food = Food()              #  Food class object initialization
        self.is_game_on = True
        self.can_turn = True

    def setup_screen(self):
        """Configure the game window size, background color, title, and animation tracer."""
        self.screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
        self.screen.bgcolor("black")
        self.screen.title("Slither-style Snake Game")
        self.screen.tracer(0)

    @staticmethod
    def snake_shape():
        """Create and return a single lime-colored circular turtle segment."""
        new_segment = turtle.Turtle(shape="circle")
        new_segment.color("lime")
        return new_segment

    def head(self):
        """Return the first segment (head) of the snake."""
        return self._segments[0]

    @staticmethod
    def draw_a_circle():
        """Create a snake segment and lift its pen so it doesn't draw lines when moving."""
        new_segment = Slither.snake_shape()
        new_segment.penup()
        return new_segment

    def draw_three_circle(self):
        """Generate the initial 3-segment snake positioned horizontally at the starting point."""
        x = START_POINT   # 0 as starting point
        for i in range(3):
            new_segment = Slither.draw_a_circle()
            new_segment.goto(x, 0)
            self._segments.append(new_segment)
            x -= MOVE_DISTANCE  # the body(segment 1 and 2) trails to the left behind the head

    def extend_segment(self):
        """Add a new segment to the end of the snake."""
        new_segment = self.draw_a_circle()
        tail_position = self._segments[-1].position()  # Place the new segment at the current tail's coordinates
        new_segment.goto(tail_position)
        self._segments.append(new_segment)

    def make_snake_move(self):
        """Run the main game loop."""
        self.keyboard_action()  # Keyboard controls - registers once
        while self.is_game_on:
            self.screen.update()  # Updates movement
            time.sleep(DELAY)
            self.move_forward()
            self.check_bounds()
            # Collision checks
            self.detect_collision_with_food()
            self.detect_collision_with_tail()
        self.screen.exitonclick() # Keep window open

    def move_forward(self):
        """Move the snake forward by shifting each body segment to the position of the segment ahead of it."""
        for i in range(len(self._segments) - 1, 0, -1):
            new_x = self._segments[i - 1].xcor()
            new_y = self._segments[i - 1].ycor()
            self._segments[i].goto(new_x, new_y)
        # Move the head forward by 20 pixels in its current direction
        self.head().forward(MOVE_DISTANCE)
        self.can_turn = True

    def check_bounds(self):
        """Wrap the snake to the opposite edge if it crosses any screen boundary."""
        x = self.head().xcor()
        y = self.head().ycor()
        if x > X_LIMIT:
            self.head().setx(-X_LIMIT)
            # self.scoreboard.game_over()
            # self.is_game_on = False
        elif x < -X_LIMIT:
            self.head().setx(X_LIMIT)
            # self.scoreboard.game_over()
            # self.is_game_on = False
        if y > Y_LIMIT:
            self.head().sety(-Y_LIMIT)
            # self.scoreboard.game_over()
            # self.is_game_on = False
        elif y < -Y_LIMIT:
            self.head().sety(Y_LIMIT)
            # self.scoreboard.game_over()
            # self.is_game_on = False

    def keyboard_action(self):
        """Enable keyboard input and bind arrow keys to the snake's movement controls."""
        self.screen.listen()
        self.screen.onkey(self.move_up, "Up")
        self.screen.onkey(self.move_down, "Down")
        self.screen.onkey(self.move_left, "Left")
        self.screen.onkey(self.move_right, "Right")

    def move_up(self):
        """Turn the snake upward if not currently moving down."""
        if self.can_turn and self.head().heading() != DOWN:
            self.head().setheading(UP)
            self.can_turn = False

    def move_down(self):
        """Turn the snake downward if not currently moving up."""
        if self.can_turn and self.head().heading() != UP:
            self.head().setheading(DOWN)
            self.can_turn = False

    def move_left(self):
        """Turn the snake left if not currently moving right."""
        if self.can_turn and self.head().heading() != RIGHT:
            self.head().setheading(LEFT)
            self.can_turn = False

    def move_right(self):
        """Turn the snake right if not currently moving left."""
        if self.can_turn and self.head().heading() != LEFT:
            self.head().setheading(RIGHT)
            self.can_turn = False

    def detect_collision_with_food(self):
        """Extend the snake, reposition food, and increment the score when the head is within 20 pixels of the
        food"""
        if self.head().distance(self.food) < 20:
            self.food.refresh()                 # Reposition the food
            self.extend_segment()               # Adds a segment to the snake at the end
            self.scoreboard.increase_score()    # Increments the player's score.

    def detect_collision_with_tail(self):
        """End the game if the snake's head collides with any of its own body segments."""
        for segment in self._segments[1:]:
            if self.head().distance(segment) < 15:
                self.is_game_on = False
                self.scoreboard.game_over()
                break




