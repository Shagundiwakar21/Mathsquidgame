
import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Math Squid Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (10, 12, 25)
GREEN = (0, 255, 150)
RED = (255, 60, 90)
BLUE = (50, 150, 255)
PURPLE = (150, 80, 255)
YELLOW = (255, 210, 50)
GRAY = (70, 75, 100)
DARK = (20, 24, 45)

# Fonts
font = pygame.font.Font(None, 48)
title_font = pygame.font.Font(None, 65)
small_font = pygame.font.Font(None, 30)

# Clock
clock = pygame.time.Clock()

# Game Variables
player_score = 0
target_score = 300
won = False
game_over = False

# Buttons
buttons = [
    {"rect": pygame.Rect(60, 440, 100, 60),
     "text": "+150", "op": "add", "val": 150},

    {"rect": pygame.Rect(185, 440, 100, 60),
     "text": "-50", "op": "sub", "val": 50},

    {"rect": pygame.Rect(310, 440, 100, 60),
     "text": "x2", "op": "mul", "val": 2},

    {"rect": pygame.Rect(435, 440, 100, 60),
     "text": "/10", "op": "div", "val": 10},

    {"rect": pygame.Rect(560, 440, 100, 60),
     "text": "-30", "op": "sub", "val": 30},

    {"rect": pygame.Rect(685, 440, 100, 60),
     "text": "+45", "op": "add", "val": 45},
]

# Used buttons
used_buttons = set()

# Restart Button
restart_rect = pygame.Rect(300, 520, 200, 55)


# Reset Game Function
def restart_game():

    global player_score, won, game_over

    player_score = 0
    won = False
    game_over = False

    used_buttons.clear()


# Draw Button Function
def draw_button(rect, text, color):

    pygame.draw.rect(
        screen, color, rect, border_radius=12
    )

    pygame.draw.rect(
        screen, WHITE, rect, 2, border_radius=12
    )

    button_text = small_font.render(
        text, True, WHITE
    )

    text_rect = button_text.get_rect(
        center=rect.center
    )

    screen.blit(button_text, text_rect)


# Draw Background
def draw_background():

    screen.fill(BLACK)

    # Grid
    for x in range(0, WIDTH, 40):
        pygame.draw.line(
            screen, (25, 30, 50),
            (x, 0), (x, HEIGHT)
        )

    for y in range(0, HEIGHT, 40):
        pygame.draw.line(
            screen, (25, 30, 50),
            (0, y), (WIDTH, y)
        )

    # Decorative circles
    pygame.draw.circle(
        screen, PURPLE, (30, 100), 5
    )

    pygame.draw.circle(
        screen, BLUE, (760, 150), 5
    )

    pygame.draw.circle(
        screen, GREEN, (700, 350), 5
    )


# Draw Player
def draw_player():

    # Body
    pygame.draw.circle(
        screen, GREEN, (200, 260), 55
    )

    # Eyes
    pygame.draw.circle(
        screen, BLACK, (180, 245), 7
    )

    pygame.draw.circle(
        screen, BLACK, (220, 245), 7
    )

    # Smile
    pygame.draw.arc(
        screen, BLACK,
        (180, 255, 40, 30),
        math.pi, 2 * math.pi, 3
    )

    # Player label
    label = font.render(
        "PLAYER", True, GREEN
    )

    screen.blit(label, (140, 335))


# Draw Guard
def draw_guard():

    # Body
    pygame.draw.circle(
        screen, RED, (600, 260), 55
    )

    # Mask
    pygame.draw.circle(
        screen, BLACK, (600, 260), 35
    )

    # Eyes
    pygame.draw.circle(
        screen, WHITE, (585, 250), 6
    )

    pygame.draw.circle(
        screen, WHITE, (615, 250), 6
    )

    # Mouth
    pygame.draw.line(
        screen, WHITE,
        (585, 275), (615, 275), 3
    )

    # Guard label
    label = font.render(
        "GUARD", True, RED
    )

    screen.blit(label, (550, 335))


# Main Game Loop
running = True

while running:

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_pos = event.pos

                # Restart button
                if restart_rect.collidepoint(mouse_pos):
                    restart_game()

                elif not game_over:

                    # Check operation buttons
                    for i, btn in enumerate(buttons):

                        # Skip used buttons
                        if i in used_buttons:
                            continue

                        if btn["rect"].collidepoint(mouse_pos):

                            # Perform operation
                            if btn["op"] == "add":
                                player_score += btn["val"]

                            elif btn["op"] == "sub":
                                player_score -= btn["val"]

                            elif btn["op"] == "mul":
                                player_score *= btn["val"]

                            elif btn["op"] == "div":
                                player_score //= btn["val"]

                            # Mark button as used
                            used_buttons.add(i)

                            # Check result
                            if player_score == target_score:

                                won = True
                                game_over = True

                            elif player_score > target_score:

                                won = False
                                game_over = True

                            # No buttons left
                            elif len(used_buttons) == len(buttons):

                                game_over = True
                                won = False

                            break

    # Background
    draw_background()

    # Title
    title = title_font.render(
        "MATH SQUID GAME", True, GREEN
    )

    title_rect = title.get_rect(
        center=(400, 65)
    )

    screen.blit(title, title_rect)

    # Score Panels
    pygame.draw.rect(
        screen, DARK,
        (70, 145, 260, 65),
        border_radius=12
    )

    pygame.draw.rect(
        screen, DARK,
        (470, 145, 260, 65),
        border_radius=12
    )

    # Player Score
    score_text = font.render(
        f"Score: {player_score}", True, GREEN
    )

    screen.blit(score_text, (115, 160))

    # Target Score
    target_text = font.render(
        f"Target: {target_score}", True, RED
    )

    screen.blit(target_text, (510, 160))

    # Characters
    draw_player()
    draw_guard()

    # Instructions
    instruction = small_font.render(
        "Choose your operations carefully!", True, WHITE
    )

    screen.blit(instruction, (220, 395))

    # Draw available buttons only
    for i, btn in enumerate(buttons):

        if i not in used_buttons:

            draw_button(
                btn["rect"],
                btn["text"],
                BLUE
            )

    # Game Result
    if game_over:

        if won:
            message = "YOU WIN!"
            color = GREEN

        elif player_score > target_score:
            message = "YOU WIN"
            color = GREEN

        else:
            message = "GAME OVER"
            color = RED

        result = font.render(
            message, True, color
        )

        result_rect = result.get_rect(
            center=(400, 365)
        )

        screen.blit(result, result_rect)

    # Restart Button
    draw_button(
        restart_rect,
        "RESTART GAME",
        PURPLE
    )

    # Display
    pygame.display.flip()

    clock.tick(60)


# Quit
pygame.quit()
sys.exit()
