
import pygame
import random
import math
import sys
import array

pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=1)

width = 600
height = 600

window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simon Says")

font = pygame.font.SysFont(None, 50)
small_font = pygame.font.SysFont(None, 40)

green = (0, 255, 0)
red = (255, 0, 0)
blue = (0, 0, 255)
purple = (128, 0, 128)
white = (255, 255, 255)
black = (0, 0, 0)
orange = (255, 165, 0)
yellow = (255, 255, 0)
pink = (255, 192, 203)
brown = (165, 42, 42)

# Button rectangles
buttons = {
    0: pygame.Rect(50, 50, 240, 240),
    1: pygame.Rect(310, 50, 240, 240),
    2: pygame.Rect(50, 310, 240, 240),
    3: pygame.Rect(310, 310, 240, 240)
}

bright_colors = [red, white, orange, yellow]
dark_colors = [green, blue, purple, black]

# Generate sound tones
def generate_tone(frequency, duration=0.4, volume=0.5):

    sample_rate = 44100
    n_samples = int(sample_rate * duration)

    buf = array.array("h")

    for s in range(n_samples):
        t = s / sample_rate
        value = int(volume * 32767 * math.sin(2 * math.pi * frequency * t))
        buf.append(value)

    return pygame.mixer.Sound(buffer=buf)

sounds = [
    generate_tone(440),
    generate_tone(554),
    generate_tone(659),
    generate_tone(785)
]

# Game variables
sequence = []
player_sequence = []
score = 0
showing_sequence = False
game_over = False

clock = pygame.time.Clock()

# Draw buttons
def draw_buttons(highlight=None):

    for i in range(4):

        color = bright_colors[i] if i == highlight else dark_colors[i]

        pygame.draw.rect(window, color, buttons[i], border_radius=20)

# Flash button
def flash_button(index):

    draw_buttons(index)
    pygame.display.update()

    sounds[index].play()
    pygame.time.delay(400)

    draw_buttons()
    pygame.display.update()

    pygame.time.delay(200)

# Show sequence
def show_sequence():

    global showing_sequence

    showing_sequence = True

    pygame.time.delay(500)

    for color in sequence:
        flash_button(color)

    showing_sequence = False

# Reset game
def reset_game():

    global sequence, player_sequence, score, game_over

    sequence = []
    player_sequence = []
    score = 0
    game_over = False

# Main game loop
running = True

while running:

    window.fill(purple)

    if not game_over:

        draw_buttons()

        score_text = font.render("Score: " + str(score), True, white)
        window.blit(score_text, (220, 10))

    else:

        game_text = font.render("GAME OVER", True, white)
        restart_text = small_font.render("Click to restart", True, white)

        window.blit(game_text, (190, 220))
        window.blit(restart_text, (195, 280))

    pygame.display.update()

    # Add a new color to the sequence
    if not showing_sequence and not game_over:

        if len(sequence) == 0 or len(player_sequence) == len(sequence):

            pygame.time.delay(800)

            player_sequence = []

            sequence.append(random.randint(0, 3))

            show_sequence()

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if game_over:

                reset_game()

            elif not showing_sequence:

                for i in range(4):

                    if buttons[i].collidepoint(event.pos):

                        flash_button(i)

                        player_sequence.append(i)

                        # Check player's answer
                        if player_sequence[-1] != sequence[len(player_sequence) - 1]:

                            game_over = True

                        # Check whether the complete sequence is correct
                        elif len(player_sequence) == len(sequence):

                            score += 1

    clock.tick(60)

pygame.quit()
sys.exit()
