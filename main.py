import math
import turtle

angle = 60
a = math.radians(angle)

sin = math.sin(a)
cos = math.cos(a)

print("Синус:", round(sin, 4))
print("Косинус:", round(cos, 4))
print("Косинус 90:", round(math.cos(math.radians(90)), 4))
print("sin² + cos² =", round(math.pow(sin, 2) + math.pow(cos, 2), 4))

t = turtle.Turtle()
t.speed(3)
t.pensize(3)

t.forward(200 * cos)
t.write("90")

t.left(90)
t.forward(200 * sin)
t.write("sin")

t.goto(0, 0)
t.write("60")

turtle.done()