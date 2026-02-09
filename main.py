from turtle import Turtle, Screen
screen = Screen()
screen.setup(width=800, height=600)
colors = ["red", "green", "blue", "yellow", "purple", "pink", "black", "beige"]
y_position = [-100,-70,-40,-10,20,50,80,110]

for turtle_index in range(0,8):
    turtle = Turtle(shape="turtle")
    turtle.color(colors[turtle_index])
    turtle.penup()
    turtle.goto(-250,y_position[turtle_index])

screen.exitonclick()