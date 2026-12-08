import turtle
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, L_PADDLE_POSITION, R_PADDLE_POSITION, DISTANCE, DELAY, X_LIMIT, Y_LIMIT
from paddle import Paddle
from ball import Ball
import time
from scoreboard import ScoreBoard


class Pong:
    """Manage the game state, screen setup, controls, and collision detection for Pong."""
    def __init__(self):
        """Initialize the game window, paddles, ball, scoreboard, and active game flag."""
        self.screen = turtle.Screen()
        self.setup_screen()  # Set up window dimensions, black bg, and tracer(0)
        self.paddle_player1 = Paddle()
        self.paddle_player1.set_paddle_position(L_PADDLE_POSITION)
        self.paddle_player2 = Paddle()
        self.paddle_player2.set_paddle_position(R_PADDLE_POSITION)
        self.ball = Ball()
        self.scoreboard = ScoreBoard()
        self.is_game_on = True

    def setup_screen(self):
        """Configure the game window size, background color, title, and animation tracer."""
        self.screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
        self.screen.bgcolor("black")
        self.screen.title("Pong")
        self.screen.tracer(0)

    def start_game(self):
        """Bind controls, launch the ball, and run the main animation loop until game over."""
        self.keyboard_action()  # Keyboard controls
        self.ball.throw_ball()
        while self.is_game_on:
            self.screen.update()
            time.sleep(DELAY)
            self.ball.move_forward()
            # Wall collision check
            self.check_bounds_with_wall()
            self.detect_collision_with_paddle()
            self.announce_winner()
        self.screen.update()
        self.screen.exitonclick()  # Keep window open

    def keyboard_action(self):
        """Bind 'w'/'s' (case-insensitive) and Up/Down arrow keys to player paddle movements and listen for input."""
        self.screen.listen()
        # Use lambda to pass arguments when the "Up" arrow key is pressed
        self.screen.onkey(lambda: self.paddle_player1.move_up(DISTANCE), "w")
        self.screen.onkey(lambda: self.paddle_player1.move_up(DISTANCE), "W")
        self.screen.onkey(lambda: self.paddle_player1.move_down(DISTANCE), "s")
        self.screen.onkey(lambda: self.paddle_player1.move_down(DISTANCE), "S")
        self.screen.onkey(lambda: self.paddle_player2.move_up(DISTANCE), "Up")
        self.screen.onkey(lambda: self.paddle_player2.move_down(DISTANCE), "Down")

    def detect_collision_with_paddle(self):
        """Reverse the ball's horizontal direction when it strikes either player's paddle."""
        # Bounce off right or left paddle
        heading = self.ball.heading()
        # Prevent the ball from getting trapped inside a paddle and multiple bounce
        moving_right = heading < 90 or heading > 270
        moving_left = 90 < heading < 270

        hit_right = moving_right and self.ball.distance(self.paddle_player2) < 50 and self.ball.xcor() > self.paddle_player2.xcor() - 25
        hit_left = moving_left and self.ball.distance(self.paddle_player1) < 50 and self.ball.xcor() < self.paddle_player1.xcor() + 25
        if hit_right or hit_left:
            self.ball.bounce_x()

    def check_bounds_with_wall(self):
        """Award points and reset the ball on side-wall misses, and bounce off top/bottom walls."""
        # Game over if ball passes left or right boundary
        if self.ball.xcor() > X_LIMIT:
            self.scoreboard.increase_player1_score()
            self.ball.reset_position()

        if self.ball.xcor() < -X_LIMIT:
            self.scoreboard.increase_player2_score()
            self.ball.reset_position()

        # Bounce off top and bottom walls
        if self.ball.ycor() > Y_LIMIT or self.ball.ycor() < -Y_LIMIT:
            self.ball.bounce_y()

    def announce_winner(self):
        """Check if either player reached 5 points, display the winner, and end the game loop."""
        if self.scoreboard.player1_score == 5:
            self.scoreboard.winner = "Player 1"
            self.scoreboard.game_over()
            self.is_game_on = False

        elif self.scoreboard.player2_score == 5:
            self.scoreboard.winner = "Player 2"
            self.scoreboard.game_over()
            self.is_game_on = False










