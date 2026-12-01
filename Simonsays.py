import pygame
import random
import math
import sys
import array
pygame.init()
pygame.mixer.init(frequency=4400, size = -16, channels = 1)
width = 600
height = 600
window = pygame.display.set_mode(width,height)
pygame.display.set_caption("Simon Says")
font = pygame.font.SysFont(None, 50)
small_font = pygame.font.SysFont(None, 50)
green = (0,255,0)
red = (255,0,0)
blue = (0,0,255)
purple = (128,0,128)
white = (255,255,255)
black = (0,0,0)
orange = (255,165,0)
yellow = (255,255,0)
pink = (255,192,203)
brown = (165,42,42)
#Button Rectangles
buttons = {0:pygame.Rect(50,50,240,240), 1:pygame.Rect(310,50,240,240), 2:pygame.Rect(50,310,240,240)}
bright_colors = [red, white, orange, yellow, pink]
dark_colors = [green, blue, purple, black, brown]
#Sound Tones
def generate_tone(frequency, duration = 0.4, volume = 0.5):
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    buf = array.array("h")
    for s in range(n_samples):
        t = s / sample_rate
        value = int(volume * 32767 * math.sin(2*math.pi * frequency * t))
        buf.append(value)

        return
    pygame.mixer.Sound(buffer=buf)

sounds = [
    generate_tone(440),
    generate_tone(554),
    generate_tone(659),
    generate_tone(785)
]
#Game Variables
sequence = []
player_sequence = []
score = 0
showing_sequence = False
game_over = False
clock = pygame.time.Clock()