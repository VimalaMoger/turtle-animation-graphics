from turtle import Turtle

ALIGN = 'center'
FONT = ('Arial', 24, 'normal')


class ScoreBoard(Turtle):
    """Manage and display the player's score and game-over state."""

    def __init__(self):
        """Initialize the scoreboard at the top of the screen with a score of 0."""
        super().__init__()
        self.score = 0
        self.color("yellow")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        self.update_scoreboard()

    def update_scoreboard(self):
        """Render the current score on the screen."""
        self.write(f"Score: {self.score}", move=False, align=ALIGN, font=FONT)

    def increase_score(self):
        """Increment the score by 1 and refresh the display."""
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def game_over(self):
        """Display the 'Game Over' message at the center of the screen."""
        self.goto(0, 0)
        self.write("Game Over", move=False, align=ALIGN, font=FONT)
