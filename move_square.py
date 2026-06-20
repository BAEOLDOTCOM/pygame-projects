import pygame

pygame.init()

screen = pygame.display.set_mode((640,480))

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
X = 300
Y = 200
speed = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        X -= speed
    if keys[pygame.K_RIGHT]:
        X += speed
    if keys[pygame.K_UP]:
        Y -= speed
    if keys[pygame.K_DOWN]:
        Y += speed

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, (X, Y, 50, 50))
    pygame.display.flip()

pygame.quit()
