import time
import turtle
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, MOVE_DISTANCE, UP, DOWN, LEFT, RIGHT, START_POINT, X_LIMIT, Y_LIMIT, DELAY
from scoreboard import ScoreBoard
from slither_game.food import Food


class Slither:

    def __init__(self):
        self.__segments = []
        self.setup_screen()             #  Set up window dimensions, black bg, and tracer(0) FIRST
        self.scoreboard = ScoreBoard()  #  ScoreBoard class object initialization -draws cleanly onto the configured screen
        self.food = Food()              #  Food class object initialization
        self.screen = None
        self.is_game_on = True
        self.can_turn = True

    def setup_screen(self):
        """Set up screen with background with black"""
        self.screen = turtle.Screen()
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
        x = START_POINT   # 0 as starting point
        for i in range(3):
            new_segment = Slither.draw_a_square()
            new_segment.goto(x, 0)  # place segment in a row
            self.__segments.append(new_segment)
            x -= MOVE_DISTANCE  # the body(segment 1 and 2) trails to the left behind the head

    def extend_segment(self):
        new_segment = self.draw_a_square()
        # Place the new segment at the current tail's coordinates
        tail_position = self.__segments[-1].position()
        new_segment.goto(tail_position)
        self.__segments.append(new_segment)

    def make_snake_move(self):
        """Move Slither"""
        self.setup_screen()
        self.make_three_squares()
        self.keyboard_action()  # register once
        while self.is_game_on:
            self.screen.update()
            time.sleep(DELAY)
            self.move_forward()
            self.check_bounds()
            self.detect_collision_with_food()
            self.detect_collision_with_tail()
        self.screen.exitonclick() # Keep window open

    def move_forward(self):
        for i in range(len(self.__segments) - 1, 0, -1):
            new_x = self.__segments[i - 1].xcor()
            new_y = self.__segments[i - 1].ycor()
            self.__segments[i].goto(new_x, new_y)
        self.head().forward(MOVE_DISTANCE)
        self.can_turn = True

    # Check for collision with the border - if snake hits top/bottom or left/right wall
    def check_bounds(self):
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
        self.screen.listen()
        self.screen.onkey(self.move_up, "Up")
        self.screen.onkey(self.move_down, "Down")
        self.screen.onkey(self.move_left, "Left")
        self.screen.onkey(self.move_right, "Right")

    def move_up(self):
        if self.can_turn and self.head().heading() != DOWN:
            self.head().setheading(UP)
            self.can_turn = False

    def move_down(self):
        if self.can_turn and self.head().heading() != UP:
            self.head().setheading(DOWN)
            self.can_turn = False

    def move_left(self):
        if self.can_turn and self.head().heading() != RIGHT:
            self.head().setheading(LEFT)
            self.can_turn = False

    def move_right(self):
        if self.can_turn and self.head().heading() != LEFT:
            self.head().setheading(RIGHT)
            self.can_turn = False

    def detect_collision_with_food(self):
        if self.can_turn and self.head().distance(self.food) < 15:
            self.food.refresh()
            self.extend_segment()
            self.scoreboard.increase_score()

    # Detect collision with the tail - if snake head hits its own body segments
    def detect_collision_with_tail(self):
        for segment in self.__segments[1:]:
            x = float(segment.xcor())
            y = float(segment.ycor())
            if self.head().distance(segment) < 15:
                print(x, y, " seg != head", self.head().xcor(), self.head().ycor())
                print("enter")
                self.is_game_on = False
                self.scoreboard.game_over()




