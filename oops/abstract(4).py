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
            t.left(145)

            screen.update()

screen= turtle.Screen()
screen.bgcolor("black")
screen.tracer(0)

t=turtle.Turtle()
t.speed(20)
t.color("white")
t.pensize(12)

flower=Flower()

def animate():
    flower.draw()
    screen.ontimer(animate,50)
animate()
turtle.done()