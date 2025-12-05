import pygame
pygame.init()

p = pygame.display.set_mode((500, 300))
pygame.display.set_caption("Two Sprites")

# random variable names
a = pygame.Rect(50, 120, 40, 40)   # sprite 1
b = pygame.Rect(200, 120, 40, 40)  # sprite 2

x1, y1 = 2, 0   # movement for sprite 1
x2, y2 = -2, 0  # movement for sprite 2

run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False

    # move sprites
    a.x += x1
    b.x += x2

    # simple bounce
    if a.x < 0 or a.x > 460:
        x1 = -x1
    if b.x < 0 or b.x > 460:
        x2 = -x2

    p.fill((0, 0, 0))

    # different colors for each sprite
    pygame.draw.rect(p, (255, 0, 0), a)   # red
    pygame.draw.rect(p, (0, 255, 0), b)   # green

    pygame.display.update()

pygame.quit()
