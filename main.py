from turtle import Turtle,Screen
import random
is_race_on = False
screen=Screen()
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make your bet",prompt="Which turtle will win the race? Enter a color (red/blue/green/yellow/purple): ")


def initialize(obj,color_turtle,y):
    obj.shape("turtle")
    obj.color(color_turtle)
    obj.penup()
    obj.goto(-240,y)


red = Turtle()
blue = Turtle()
green = Turtle()
yellow = Turtle()
purple = Turtle()

racers = [
    (red, "red", -160),
    (blue, "blue", -120),
    (green, "green", -80),
    (yellow, "yellow", -40),
    (purple, "purple", 0)
]
for turtle,color,y in racers:
    initialize(turtle,color,y)

if user_bet:
    is_race_on = True
winner=""
while is_race_on:
    for turtle,_,_ in racers:
        random_distance=random.randint(0,10)
        turtle.forward(random_distance)
        if turtle.xcor() > 230:
            winner = turtle.color()
            is_race_on = False
            break



if user_bet == winner[0]:
    print(f"You win! Color: {winner[0]} won!")
else:
    print(f"You lose! Color: {winner[0]} won!")

screen.exitonclick()