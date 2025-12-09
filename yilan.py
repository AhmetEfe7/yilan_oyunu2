import turtle
import random

ekran=turtle.Screen()
ekran.bgcolor("deepskyblue")
ekran.setup(600,600)
ekran.tracer(0)
kalem=turtle.Turtle()
kalem.color("pink")
kalem.pensize(20)
kalem.shape("square")
kalem.up()
kalem.yon="dur"
yem=turtle.Turtle()
yem.up()
yem.goto(0,100)
yem.down()
yem.color("yellow")
yem.pensize(20)
yem.shape("circle")

def yukari():
    if kalem.yon!="down":
        kalem.yon="up"
def asagi():
    if kalem.yon !="up":
        kalem.yon ="down"
def saga():
    if kalem.yon!="left":
        kalem.yon="right"
def sola():
    if kalem.yon!="right":
        kalem.yon="left"
def hareket():
    x=kalem.xcor()
    y=kalem.ycor()
    if kalem.yon=="up":
        kalem.goto(x,y+20)
    if kalem.yon=="down":
        kalem.goto(x,y-20)
    if kalem.yon=="left":
        kalem.goto(x-20,y)
    if kalem.yon=="right":
        kalem.goto(x+20,y)
puan=0
def oyun():
    hareket()
    if kalem.distance(yem)<20:
        x=random.randint(-300,300)
        y=random.randint(-300,300)
        yem.up()
        yem.goto(x,y)
        yem.down()
        puan+=10
    ekran.update()
    ekran.ontimer(oyun,100)



oyun()
ekran.listen()
ekran.onkeypress(yukari,"Up")
ekran.onkeypress(asagi,"Down")
ekran.onkeypress(saga,"Right")
ekran.onkeypress(sola,"Left")

turtle.done()