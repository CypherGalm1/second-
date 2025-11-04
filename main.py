import pygame

sw = 600
sh = 600

bg = pygame.image.load("pictures/starbg.png")
nave_principal = pygame.image.load("pictures/naveprincipal.png")
asteroide_g = pygame.image.load("pictures/asteroid150.png")
asteroid_m = pygame.image.load("pictures/asteroid100.png")
asteroid_p = pygame.image.load("pictures/asteroid50.png")
alien_ship = pygame.image.load("pictures/alienShip.png")
star_special = pygame.image.load("pictures/star.png")

pygame.display.set_caption("Asteroides")
win = pygame.display.set_mode((sw, sh))

clock = pygame.time.Clock()

gameover = False

class Player(object):
    def __init__(self):
        self.img = nave_principal
        self.w = self.img.get_width()
        self.h = self.img.get_height()
        self.x = sw//2


def redrawGameWindow():
    win.blit(bg, (0,0))

    pygame.display.update()

run = True
while run:
    clock.tick(60)
    if not gameover:
        pass

    for event in pygame.event.get():
        if event.type == pygame.quit:
            run = False

    redrawGameWindow()
pygame.quit()