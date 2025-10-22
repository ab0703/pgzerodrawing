import pgzrun
from random import randint

WIDTH = 300
HEIGHT = 300
TITLE = 'Increasing Squares'

def draw():
    screen.clear()
    screen.fill('blue')
    r = randint(0,155)
    g = randint(0,255)
    b = randint(0,155)
    width = WIDTH
    height = 100


pgzrun.go()
