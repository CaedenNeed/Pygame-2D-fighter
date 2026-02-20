import pygame
import sys

# 1. Initialize Pygame
pygame.init()

# 2. Set screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("My Pygame Script")

# 3. The Game Loop
running = True
while running:
    # 4. Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # Check for the window close button
            running = False

    # 5. Drawing (example: fill the background color)
    screen.fill((0, 0, 0)) # Fill the screen with black

    # 6. Update the display
    pygame.display.flip() # Makes everything we've drawn visible

# 7. Quit Pygame
pygame.quit()
sys.exit()