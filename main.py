#!/bin/python3
import violet

screen = violet.Screen()
button = (100, 884, 520, 128)
count = 0


def draw():
    screen.fill(violet.BACKGROUND)
    screen.header('Python Share UI Test')
    screen.text_center(0, 580, violet.W, 'Count', 32, violet.MUTED)
    screen.text_center(0, 650, violet.W, str(count), 120, bold=True)
    screen.button(*button, '+1', bg=violet.ACCENT, ink=violet.BACKGROUND, size=48)
    screen.show()


draw()
for event in violet.events():
    if event.down and event.inside(*button):
        count += 1
        draw()
