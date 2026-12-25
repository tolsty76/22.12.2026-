import turtle
import random
from tkinter import font

turtle.bgcolor("darkblue")
t = turtle.Turtle()
t.speed(0)
t.color("darkgreen")
t.begin_fill()
for i in range(3):
    t.forward(300)
    t.left(120)
t.end_fill()
t.penup()
t.goto(130, 270)
t.pendown()
t.color("yellow")
t.begin_fill()
for i in range(5):
    t.forward(40)
    t.right(144)
t.end_fill()
t.penup()
t.goto(130, 0)
t.color("brown")
t.pendown()
t.begin_fill()
for i in range(2):
    t.forward(40)
    t.right(90)
    t.forward(50)
    t.right(90)
t.end_fill()
for i in range(50):
    v = random.randint(-300, 300)
    g = random.randint(-200, 200)
    t.begin_fill()
    t.color("white")
    t.end_fill()
    t.penup()
    t.goto(v, g)
    t.pendown()
    t.dot(5)
t.end_fill()
t.penup()
t.goto(70, -70)
t.pendown()
t.color("gold")
t.begin_fill()
t.write(
    "с новым годом",
    align="center",
    font=("Arial", 36, "bold")
)
t.end_fill()
turtle.done()

