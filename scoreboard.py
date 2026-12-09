FONT = ("Courier", 24, "normal")

from turtle import Turtle
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("black")
        self.hideturtle()
        self.penup()
        self.score = 1
        self.goto(-280,260)
        self.write(f"Level:{self.score}",align="left",font=FONT)

    def increase_level(self):
        self.score += 1
        self.clear()
        self.write(f"Level:{self.score}", align="left", font=FONT)


    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align="center", font=FONT)

