import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Pygame Learn')

x = 400
y = 300
speed = 10

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_DOWN]:
        y += speed
    if keys[pygame.K_UP]:
        y -= speed
    if x > 800 or x < 0:
        x = max(0, min(800, x))
        y = max(0, min(600, y))
    if y > 600 or y < 0:
        x = max(0, min(800, x))
        y = max(0, min(600, y))
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 0), (x, y), 25)
    pygame.display.flip()

pygame.quit()