import pygame
pygame.init()

# Set up the window
win = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pong")

# Paddle properties
left_paddle_x = 50
left_paddle_y = 250
paddle_width = 20
paddle_height = 100
paddle_speed = 5

right_paddle_x = 730
right_paddle_y = 250

# Ball properties
ball_x = 400
ball_y = 300
ball_size = 20
ball_speed_x = 5
ball_speed_y = 5

# Colors
WHITE = (255, 255, 255)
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
    
    # Move paddles
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and left_paddle_y > 0:
        left_paddle_y -= paddle_speed
    if keys[pygame.K_s] and left_paddle_y < 500:
        left_paddle_y += paddle_speed
    if keys[pygame.K_UP] and right_paddle_y > 0:
        right_paddle_y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle_y < 500:
        right_paddle_y += paddle_speed
    
    # Move ball
    ball_x += ball_speed_x
    ball_y += ball_speed_y
    
    # Ball collision with top and bottom
    if ball_y <= 0 or ball_y >= 580:
        ball_speed_y = -ball_speed_y
    
    # Ball collision with paddles
    if (ball_x <= left_paddle_x + paddle_width and 
        left_paddle_y <= ball_y <= left_paddle_y + paddle_height):
        ball_speed_x = -ball_speed_x
    
    if (ball_x + ball_size >= right_paddle_x and 
        right_paddle_y <= ball_y <= right_paddle_y + paddle_height):
        ball_speed_x = -ball_speed_x
    
    # Reset ball if it goes past paddles
    if ball_x <= 0 or ball_x >= 800:
        ball_x = 400
        ball_y = 300
    
    # Draw everything
    win.fill(BLACK)
    pygame.draw.rect(win, WHITE, (left_paddle_x, left_paddle_y, paddle_width, paddle_height))
    pygame.draw.rect(win, WHITE, (right_paddle_x, right_paddle_y, paddle_width, paddle_height))
    pygame.draw.circle(win, WHITE, (int(ball_x), int(ball_y)), ball_size)
    pygame.display.update()

pygame.quit() 