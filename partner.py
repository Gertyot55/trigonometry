import math
import turtle

def calc_sin_sq(angle_deg):
    rad = math.radians(angle_deg)
    return math.pow(math.sin(rad), 2)

def calc_cos_sq(angle_deg):
    rad = math.radians(angle_deg)
    return math.pow(math.cos(rad), 2)

def draw_circle(radius, angle_deg):
    screen = turtle.Screen()
    t = turtle.Turtle()
    t.speed(3)

    t.penup()
    t.goto(0, -radius)
    t.pendown()
    t.circle(radius)

    rad = math.radians(angle_deg)
    x = radius * math.cos(rad)
    y = radius * math.sin(rad)

    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.color("blue")
    t.goto(x, y)

    t.color("red")
    t.goto(x, 0)
    t.goto(0, 0)

    screen.mainloop()


if __name__ == "__main__":
    angle = 60
    s = calc_sin_sq(angle)
    c = calc_cos_sq(angle)
    print("sin^2:", round (s, 4))
    print("cos^2:", round(c, 4))
    print("Сумма (тождество):", s + c)
    draw_circle(200, angle)