import turtle

t = turtle.Turtle()
s = turtle.Screen()
colors = ['red', 'purple', 'blue', 'green', 'orange', 'yellow']
s.bgcolor('black')
t.speed('fastest')
t.hideturtle()

while True:
    for x in range(200):
        t.pencolor(colors[x%len(colors)])
        t.width(x/100 +1)
        t.fd(x)
        t.lt(59)
    t.rt(239)

    for x in range(200, 0, -1):
        t.pencolor('black')
        t.width(x/100 +7)
        t.fd(x)
        t.rt(59)