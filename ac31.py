import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
window_size = (640, 480)
screen = pygame.display.set_mode(window_size)
pygame.display.set_caption("My first game screen")

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 48)
text = font.render("Hello Codingal!", True, BLACK)
text_rect = text.get_rect(center=(window_size[0] // 2, window_size[1] // 2))

rect_color = BLACK
rect_position = pygame.Rect(200, 100, 200, 100)  # x, y, width, height

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)  # Make background white
    pygame.draw.rect(screen, rect_color, rect_position)  # Draw rectangle
    screen.blit(text, text_rect)

    pygame.display.flip()

pygame.quit()