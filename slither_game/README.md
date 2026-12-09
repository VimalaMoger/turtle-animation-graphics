# Slither-Style Snake Game

A classic Snake game built in Python using the `turtle` module and Object-Oriented Programming (OOP).

## How It Works
* **`Slither`** Class (`slither_game/slither.py`): Initializes `ScoreBoard` and `Food` objects inside its `__init__` method, builds the initial 3-segment snake, handles arrow-key movement, wraps the snake across screen edges, and checks for food and tail collisions.
* **`Food`** Class (`slither_game/food.py`): Extends the `Turtle` class. Creates a red circular food turtle that jumps to a new random position whenever the food is cleared (eaten).
* **`ScoreBoard`** Class (`slither_game/scoreboard.py`): 
 - Extends the `Turtle` class and handles three main tasks:
 - Calculates the player's score. 
 - Updates and refreshes the score display at the top of the screen.
 - Displays the `'Game Over'` message in the center of the screen when the snake collides with its tail.

* Main Entry Point (`main.py`): Instantiates a `Slither` object and invokes `make_snake_move()` to bind controls and run the main game loop.

## Controls

| Key           | Action        |
| ------------- | ------------- |
| Up Arrow      | Move Up       |
| Down Arrow    | Move Down     |
| Left Arrow    | Move Left     |
| Right Arrow   | Move Right    |
| Mouse Click   | Exit          |

## Running the Game
Python 3 is installed. From current project directory:
```bash
   python main.py
   ```


## Project Structure
```text
slither_game/
├── constants.py
├── main.py
├── food.py
├── scoreboard.py
├── slither.py
└── README.md
```