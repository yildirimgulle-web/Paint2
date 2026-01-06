import turtle
import math

def birim(x,y):
    return x*40,y*40

ekran=turtle.Screen()
ekran.bgcolor("white")
ekran.setup(1280,1280)
kalem=turtle.Turtle()
kalem.color("cyan")
kalem.shape("turtle")
kalem.pensize(5)
kalem.up()
kalem.goto(-640,0)
kalem.down()
kalem.forward(1280)

kalem.up()
kalem.goto(0,640)
kalem.down()
kalem.right(90)
kalem.forward(1280)
def sin(x):
    return math.sin(x)
def ciz(f):
    x1=-10
    x2=10
    ilknokta=True
    while x1<=x2:
        y=f(x1)
        s1,s2=birim(x,y)
        if ilknokta:
            kalem.up()
            kalem.goto(s1,s2)
            kalem.down()
            ilknokta=False
        else:
            kalem.goto(s1,s2)
        x+=0.05
y=sin(x)

turtle.done()