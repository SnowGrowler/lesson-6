import turtle

turtle.Screen().bgcolor("Orange")

sc = turtle.Screen()
sc.setup(400, 300)
turtle.title("Welcome to Turtle")

board = turtle.Turtle()

for i in range(4):
    board.fd(100)
    board.lt(90)


turtle.mainloop()