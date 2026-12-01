import random
import pygame

pygame.init()
ekran = pygame.display.set_mode((800, 450))
pygame.display.set_caption("Savaş Oyunu")
saat = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

OYUNCU_MAX_CAN = 100
CANAVAR_MAX_CAN = 60
CANAVAR_HASAR = 7

oyuncu_can = OYUNCU_MAX_CAN
canavar_can = CANAVAR_MAX_CAN
mesaj = "SPACE tuşuyla vur!!!"
bitti =  False

def can_cubugu(x, y, can, max_can):
    pygame.draw.rect(ekran, (90,30 ,30), (x, y, 150, 16))
    pygame.draw.rect(ekran, (60, 200, 90), (x, y, 150 * can / max_can, 16))

calisiyor = True
while calisiyor:
    for olay in pygame.event.get():
        if olay.type == pygame.QUIT:
            calisiyor = False

        if olay.type == pygame.KEYDOWN and olay.key == pygame.K_SPACE and not bitti:
             hasar = random.randint(5,10)
             canavar_can -= hasar
             mesaj = f"{hasar} hasar verdin."

             if canavar_can <= 0:
                 canavar_can = 0
                 mesaj = "Canavarı yendin!!!!!!"
                 bitti = True
             else:
                 oyuncu_can -= CANAVAR_HASAR
                 mesaj += f" Canavar sana {CANAVAR_HASAR} vurdu."
                 if oyuncu_can <= 0:
                     oyuncu_can = 0
                     mesaj = "Kaybettin..."
                     bitti = True

    ekran.fill((30, 30, 40))
    pygame.draw.rect(ekran, (80, 200, 120), (100, 250, 60, 100))
    pygame.draw.rect(ekran, (200, 60, 60), (600, 250, 60, 100))
    can_cubugu(55, 220, oyuncu_can, OYUNCU_MAX_CAN)
    can_cubugu(555, 220, canavar_can, CANAVAR_MAX_CAN)
    yazi = font.render(mesaj, True, (240, 240, 240))
    ekran.blit(yazi, (300,100))

    pygame.display.flip()
    saat.tick(60)

pygame.quit()