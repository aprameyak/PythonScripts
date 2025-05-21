import pygame
pygame.init()

# Set up the display
WINDOW_SIZE = (800, 600)
win = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption("Simple Movement Game")

# Player properties
x = 400
y = 300
width = 40
height = 60
vel = 5

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Game loop
run = True
clock = pygame.time.Clock()

while run:
    # Control game speed
    clock.tick(60)
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    # Handle movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > vel:
        x -= vel
    if keys[pygame.K_RIGHT] and x < WINDOW_SIZE[0] - width - vel:
        x += vel
    if keys[pygame.K_UP] and y > vel:
        y -= vel
    if keys[pygame.K_DOWN] and y < WINDOW_SIZE[1] - height - vel:
        y += vel
    if keys[pygame.K_SPACE]:
        win.fill(BLACK)  # Clear screen with black
    
    # Draw everything
    win.fill(WHITE)  # Clear screen with white
    pygame.draw.rect(win, RED, (x, y, width, height))
    pygame.display.update()

pygame.quit() 