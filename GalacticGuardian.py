import pygame
import random
import math
pygame.init()
HEIGHT = 600
WIDTH = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galactic Guardian")
clock = pygame.time.Clock()
font = pygame.font.SysFont("fredokaone", 48)
player = pygame.image.load("player")
player = pygame.transform.scale(player,(60,60))

alien = pygame.image.load("alien")
alien = pygame.transform.scale(alien,(50,50))

laser = pygame.image.load("laser")
laser = pygame.transform.scale(laser,(5,15))

while True:
    screen.fill("black")
