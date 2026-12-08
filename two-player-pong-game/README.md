# Pong Game (Python Turtle)

A classic two-player arcade Pong game built using Python's built-in `turtle` module and object-oriented programming.

## Features
* **Two-Player Local Multiplayer:** Real-time paddle controls for both players.
* **First-to-5 Match Play:** Tracks scores for both players, resets the ball after each point, and announces the winner when a player reaches 5 points.
* **Directional Collision Physics:** Prevents paddle double-bounces by checking the ball's heading on impact.
* **Modular Architecture:** Cleanly separated classes for the game controller (`Pong`), paddles (`Paddle`), ball (`Ball`), scoreboard (`ScoreBoard`), and configuration (`constants`).

## Controls
* **Player 1 (Left Paddle):** `W` (Up) / `S` (Down) — case-insensitive
* **Player 2 (Right Paddle):** `Up Arrow` (Up) / `Down Arrow` (Down)

## Project Structure
```text
├── main.py          # Entry point to launch the game
├── pong.py          # Main game loop, screen setup, key bindings, and collision logic
├── paddle.py        # Player paddle movement and boundary clamping
├── ball.py          # Ball movement, wall/paddle reflection, and serve resets
├── scoreboard.py    # Score display and game-over/winner announcements
└── constants.py     # Screen dimensions, coordinates, speeds, and boundary limits
```

## How to Run
1. Ensure you have **Python 3** installed (uses only the standard `turtle`, `time`, and `random` libraries).
2. Run the game from your terminal:
   ```bash
   python main.py
   ```
3. Click anywhere on the window after **Game Over** to close it.

## Implementation Notes
* **Initialization:** Setting initial paddle positions belongs inside `Pong.__init__()` so the board is fully configured before the game loop starts.
* **Passing Arguments to Key Bindings:** Because `screen.onkey()` expects a zero-argument callable, paddle movement methods that require a `distance` parameter are wrapped in a `lambda` expression:
  ```python
  self.screen.onkey(lambda: self.paddle_player1.move_up(DISTANCE), "w")
  ```
