import turtle
import random
import time
turtle.bgcolor("black")

def box():
    turtle.penup()
    turtle.color("white")
    turtle.setpos(-300,300)
    turtle.pendown()
    for i in range(4):
        turtle.fd(600)
        turtle.right(90)
    turtle.hideturtle()
def get_color():
    r = random.random()
    g = random.random()
    b = random.random()
    return (r,g,b)
def make_turtle(x,y):
    m = turtle.Turtle()
    b = get_color()
    m.hideturtle()
    m.pencolor(b)
    m.fillcolor(b)
    m.penup()
    m.shape("square")
    m.setpos(x,y)
    m.shapesize(1,4,1)
    m.showturtle()
    return m 

x = []
def draw():
    for j in range(250,0,-100):
        for i in range(-210,270,100):
            a = make_turtle(i,j)
            x.append(a)

turtle.tracer(0)    
box()
draw()
turtle.update()


ball=turtle.Turtle()
ball.penup()
ball.goto(0,-200)
ball.shape("circle")
ball.color("red")
vx=random.randint(-500,500)
vy=random.randint(200,500)


def move_ball():
    xn=ball.xcor()
    yn=ball.ycor()
    xn = vx * 0.1 + xn
    yn = vy * 0.1 + yn
    ball.goto(xn,yn)
    turtle.update()


divar=turtle.Turtle()
divar.color("white")
divar.penup()
divar.shape("square")
divar.shapesize(0.5,2,1)
divar.goto(0,-250)
divar.speed(10)
turtle.update()

def left_click():
    divar.setheading(-180)
    

def right_click():
    divar.setheading(0)
    
    

turtle.onkey(right_click,"Right")
turtle.onkey(left_click,"Left")

turtle.listen()



while True:
    divar.forward(40)
    if divar.xcor()>250:
        left_click()
    elif divar.xcor()<-250:
        right_click()
    move_ball()
    if ball.xcor() >= 280 or ball.xcor() <= -280:
        vx=-vx 
        turtle.update()

    if ball.ycor() >= 280 :
        vy=-vy 
        turtle.update()
    if ball.ycor() < -300 :
        ball.hideturtle()
        divar.hideturtle()
        turtle.update()

    if abs(ball.ycor()-divar.ycor()) < 50 and abs(ball.xcor()-divar.xcor()) < 50:
        vy=-vy
        # *(random.random())
        # vx=-vx 
        turtle.update()

    
    for i in range(len(x)):
        if abs(ball.xcor()- x[i].xcor())<40 and abs(ball.ycor()-x[i].ycor())<40:
            x[i].hideturtle()
            x[i].goto(-1000,0)
            vy=-vy
            turtle.update()
    time.sleep(0.18)







