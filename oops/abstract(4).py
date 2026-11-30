import turtle
from abc import ABC ,abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

class Flower(Shape):
    def draw(self):
        t.clear()

        for i in range(6):
            t.circle(80)
            t.left(60)

            screen.update()

screen= turtle.Screen()
screen.bgcolor("white")
screen.tracer(0)

t=turtle.Turtle()
t.speed(10)
t.color("magenta")
t.pensize(10)

flower=Flower()

def animate():
    flower.draw()
    screen.ontimer(animate,50)
animate()
turtle.done()