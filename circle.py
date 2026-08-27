import pygame

pygame.init()
screen = pygame.display.set_mode((400, 500))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.circle(screen, (21, 223, 237), (100, 100), 50)
    pygame.draw.circle(screen, (21, 223, 237), (300, 300), 50, 3)

    pygame.display.flip()
