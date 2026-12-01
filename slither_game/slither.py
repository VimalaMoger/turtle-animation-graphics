import time
from constants import MOVE_DISTANCE
import turtle
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, UP, DOWN, LEFT, RIGHT, START_POINT, X_LIMIT, Y_LIMIT, DELAY
from scoreboard import ScoreBoard
from slither_game.food import Food


class Slither:

    def __init__(self):
        self.__segments = []
        self.screen = turtle.Screen()
        self.scoreboard = ScoreBoard()  #  ScoreBoard class object initialization
        self.food = Food()              #  Food class object initialization
        self.is_game_on = True

    def setup_screen(self):
        """Set up screen with background with black"""
        self.screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
        self.screen.bgcolor("black")
        self.screen.title("Slither-style Snake Game")
        self.screen.tracer(0)

    @staticmethod
    def snake_shape():
        """Shape and color"""
        new_segment = turtle.Turtle(shape="circle")
        new_segment.color("lime")
        return new_segment

    def head(self):
        return self.__segments[0]

    @staticmethod
    def draw_a_square():
        """Draw a square"""
        new_segment = Slither.snake_shape()
        new_segment.penup()
        return new_segment

    def make_three_squares(self):
        """Draw 3 squares"""
        x = START_POINT
        for i in range(3):
            new_segment = Slither.draw_a_square()
            new_segment.goto(x, 0)  # place segment in a row
            self.__segments.append(new_segment)
            x += MOVE_DISTANCE  # move 20px to the right for next segment

    def make_snake_move(self):
        """Move Slither"""
        self.setup_screen()
        self.make_three_squares()
        while self.is_game_on:
            self.screen.update()
            time.sleep(DELAY)
            self.move_forward()
            self.check_bounds()
            self.keyboard_action()
            self.detect_collision_with_food()
        self.screen.exitonclick() # Keep window open

    def move_forward(self):
        for i in range(len(self.__segments) - 1, 0, -1):
            new_x = self.__segments[i - 1].xcor()
            new_y = self.__segments[i - 1].ycor()
            self.__segments[i].goto(new_x, new_y)
        self.head().forward(MOVE_DISTANCE)

    # Check for collision with the border/wall
    def check_bounds(self):
        x = self.head().xcor()
        y = self.head().ycor()
        if x > X_LIMIT:
            self.scoreboard.game_over()
            self.is_game_on = False
        elif x < -X_LIMIT:
            self.scoreboard.game_over()
            self.is_game_on = False
        if y > Y_LIMIT:
            self.scoreboard.game_over()
            self.is_game_on = False
        elif y < -Y_LIMIT:
            self.scoreboard.game_over()
            self.is_game_on = False

    def keyboard_action(self):
        self.screen.listen()
        self.screen.onkey(self.move_up, "Up")
        self.screen.onkey(self.move_down, "Down")
        self.screen.onkey(self.move_left, "Left")
        self.screen.onkey(self.move_right, "Right")

    def move_up(self):
        if self.head().heading() != DOWN:
            self.head().setheading(UP)
            self.check_bounds()

    def move_down(self):
        if self.head().heading() != UP:
            self.head().setheading(DOWN)
            self.check_bounds()

    def move_left(self):
        if self.head().heading() != RIGHT:
            self.head().setheading(LEFT)
            self.check_bounds()

    def move_right(self):
        if self.head().heading() != LEFT:
            self.head().setheading(RIGHT)
            self.check_bounds()

    def detect_collision_with_food(self):
        if self.head().distance(self.food) < 15:
            self.food.refresh()
            self.scoreboard.increase_score()

