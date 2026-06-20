import pygame

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

paddle_width, paddle_height = 10, 100
paddle_speed = 6

# Left paddle
left_x = 20
left_y = HEIGHT // 2 - paddle_height // 2

# Right paddle
right_x = WIDTH - 30
right_y = HEIGHT // 2 - paddle_height // 2

# Ball
ball_size = 15
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 4
ball_speed_y = 4

left_score = 0
right_score = 0
font = pygame.font.SysFont(None, 50)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        keys = pygame.key.get_pressed()
    # Left paddle: W/S
    if keys[pygame.K_w] and left_y > 0:
        left_y -= paddle_speed
    if keys[pygame.K_s] and left_y < HEIGHT - paddle_height:
        left_y += paddle_speed
    #Right paddle: Up/Down arrows
    if keys[pygame.K_UP] and right_y > 0:
        right_y -= paddle_speed
    if keys[pygame.K_DOWN] and right_y < HEIGHT - paddle_height:
        right_y += paddle_speed

    #Move ball
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Bounce off top/bottom
    if ball_y <= 0 or ball_y >= HEIGHT - ball_size:
        ball_speed_y *= -1

    #Ball rect for collision checks
    ball_rect = pygame.Rect(ball_x, ball_y, ball_size, ball_size)
    left_rect = pygame.Rect(left_x, left_y, paddle_width, paddle_height)
    right_rect = pygame.Rect(right_x, right_y, paddle_width, paddle_height)


    # Bounce off paddles
    if ball_rect.colliderect(left_rect) or ball_rect.colliderect(right_rect):
        ball_speed_x *= -1

    #Scoring
    if ball_x < 0:
        right_score += 1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_speed_x *= -1
    if ball_x > WIDTH:
        left_score += 1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_speed_x *= -1

    # Draw everything
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, (left_x, left_y, paddle_width, paddle_height))
    pygame.draw.rect(screen, WHITE, (right_x, right_y, paddle_width, paddle_height))
    pygame.draw.ellipse(screen, WHITE, ball_rect)
    pygame.draw.aaline(screen, WHITE, (WIDTH //2, 0), (WIDTH // 2, HEIGHT))

    score_text = font.render(f"{left_score}  {right_score}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()




