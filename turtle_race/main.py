from turtle import Screen
from turtles_race import TurtlesRace
from constants import WINDOW_HEIGHT, WINDOW_WIDTH

if __name__ == '__main__':
    screen = Screen()
    screen.setup(width = WINDOW_WIDTH, height = WINDOW_HEIGHT)
    screen.bgcolor("black")

    turtles_race = TurtlesRace()
    colors = turtles_race.random_color()

    while True:
        user_bet = screen.textinput(f"{colors}", "Which turtle will win the race? Enter a color: or 'q' to end")

        # Exit if user clicks 'Cancel' or types 'q'
        if user_bet is None or user_bet.strip().lower() == 'q':
            break

        formatted_bet = user_bet.strip().title()
        if  formatted_bet in colors:
            turtles_race.create_colored_turtles()
            turtles_race.start_turtle_race(formatted_bet)
            break
        else:
            print("Please enter a valid color.")

    screen.exitonclick()




