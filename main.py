import colorsys
import math
import turtle

import recorder

# ------------------------------------------------------------ settings
BALLS = 40                       # number of pendulums
CYCLE = 64.0                     # seconds after which all pendulums would be lined up again (the video shows the first quarter)
FIRST = 40                       # the slowest pendulum swings 40 times in one cycle, the next one 41 times, ...
SECONDS = 16
FPS = 30
AMPLITUDE = 290                  # how far a ball swings to the left and to the right
TOP, BOTTOM = 470, -470          # height of the first and of the last row
TAIL = 6                         # how many ghost balls follow every ball
BG = "#05030f"

screen = turtle.Screen()
screen.setup(720, 900)
screen.bgcolor(BG)
screen.title("Pendulum Wave")
screen.tracer(0)

pen = turtle.Turtle(visible=False)
pen.speed(0)
pen.penup()

# the picture is cleared and drawn again on every frame, so the recorder works in redraw mode
recorder.start("pendulum_wave", every=1, zoom=1.5, redraw=True)


def hue_colour(u, v=1.0, s=0.75):
    r, g, b = colorsys.hsv_to_rgb(0.92 - 0.45 * u, s, v)           # pink -> violet -> blue -> cyan
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


def position(n, t):
    """x position of ball number n at time t: a pure swing, with its own speed."""
    return AMPLITUDE * math.cos(2 * math.pi * (FIRST + n) * t / CYCLE)


rows = [TOP + (BOTTOM - TOP) * n / (BALLS - 1) for n in range(BALLS)]


def draw(t):
    pen.clear()
    # the rail of every ball
    pen.width(1)
    for n in range(BALLS):
        pen.pencolor(hue_colour(n / (BALLS - 1), 0.28, 0.5))
        pen.goto(-AMPLITUDE - 14, rows[n])
        pen.pendown()
        pen.goto(AMPLITUDE + 14, rows[n])
        pen.penup()
    # the wave: a line through all the balls
    pen.width(2)
    for n in range(BALLS):
        pen.pencolor(hue_colour(n / (BALLS - 1), 1.0, 0.35))
        pen.goto(position(n, t), rows[n])
        pen.pendown()
    pen.penup()
    # ghost balls (the tail), then the balls
    for k in range(TAIL, 0, -1):
        for n in range(BALLS):
            pen.goto(position(n, t - k * 0.045), rows[n])
            pen.dot(14 - 1.8 * k, hue_colour(n / (BALLS - 1), 0.9 - 0.12 * k, 0.8))
    for n in range(BALLS):
        pen.goto(position(n, t), rows[n])
        pen.dot(19, hue_colour(n / (BALLS - 1)))
        pen.dot(8, "#ffffff")


for f in range(SECONDS * FPS):
    draw(f / FPS)
    screen.update()

recorder.stop(hold=2)
turtle.done()
