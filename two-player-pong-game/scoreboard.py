from turtle import Turtle

ALIGN = 'center'
FONT = ('Arial', 20, 'normal')

class ScoreBoard(Turtle):
    """Manage and display the player's score and game-over state."""

    def __init__(self):
        """Initialize the scoreboard at the top of the screen with a score of 0."""
        super().__init__()
        self.player1_score = 0
        self.player2_score = 0
        self.winner = ""
        self.color("yellow")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        """Render the current score on the screen."""
        self.clear()
        # Player 1 Label and score
        self.goto(-200, 250)
        self.write(f"Player #1 | Score: {self.player1_score}", move=False, align=ALIGN, font=FONT)

        # Player 2 Label and score
        self.goto(200, 250)
        self.write(f"Player #2: | Score {self.player2_score}", move=False, align=ALIGN, font=FONT)

    def winner_of_the_game(self):
        """Announce the winner of the game and display the winning message."""
        self.goto(0, 40)
        self.write(f"{self.winner} is winner!", move=False, align=ALIGN, font=FONT)

    def increase_player1_score(self):
        """Increment the player 1 score by 1 and refresh the display."""
        self.player1_score += 1
        self.update_scoreboard()

    def increase_player2_score(self):
        """Increment the player 2 score by 1 and refresh the display."""
        self.player2_score += 1
        self.update_scoreboard()

    def game_over(self):
        """Display the 'Game Over' message."""
        self.winner_of_the_game()
        self.goto(0, -80)
        self.write("Game Over", move=False, align=ALIGN, font=FONT)