import turtle
t=turtle.Turtle()
turtle.bgcolor("black")
t.speed(15)

colors=["red","pink","purple","blue"]

for i in range(100):
    t.color(colors[i % 4])
    t.circle(100)
    t.left(91)

turtle.done()