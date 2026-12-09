import time
from turtle import Screen
from player import Player,FINISH_LINE_Y
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

#TODO 1: Move Turtle from start Position.
timmy = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(fun = timmy.move_timmy, key = "Up")



game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    for car in car_manager.list_of_cars:
        if timmy.distance(car) < 20:
            scoreboard.game_over()
            game_is_on = False

    if timmy.ycor() > FINISH_LINE_Y:
        timmy.restart()
        car_manager.increase_car_speed()
        scoreboard.increase_level()


screen.exitonclick()
