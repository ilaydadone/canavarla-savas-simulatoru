import random
import pygame

pygame.display.init()
pygame.font.init()

ekran = pygame.display.set_mode((800, 450))
pygame.display.set_caption("Savaş Oyunu")
saat = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)
kucuk_font = pygame.font.SysFont("arial", 18)

OYUNCU_MAX_CAN = 100
CANAVAR_MAX_CAN = 100
CANAVAR_HASAR = 7
YUMRUK_SURE = 12
TEKME_SURE = 16
ALEV_SURE = 32
CANAVAR_GECIKME = 14
ZEMIN_Y = 380
DOVUSCU_X = 180
CANAVAR_BASLANGIC_X = 620

oyuncu_can = OYUNCU_MAX_CAN
canavar_can = CANAVAR_MAX_CAN
mesaj = "SPACE = tekme, F = yumruk"
bitti = False
yumruk_sayac = 0
tekme_sayac = 0
canavar_sarsinti = 0
canavar_bekleme = 0

alev_sayac = 0
alev_x = 0.0
alev_y = 0.0
alev_hasar_verildi = False


def can_cubugu(x, y, can, max_can):
    pygame.draw.rect(ekran, (90, 30, 30), (x, y, 150, 16))
    oran = max(0, can) / max_can
    pygame.draw.rect(ekran, (60, 200, 90), (x, y, 150 * oran, 16))


def dovuscu_ciz(x, y, yumruk, tekme):
    renk = (80, 200, 120)
    ten = (240, 210, 170)

    pygame.draw.line(ekran, renk, (x, y - 60), (x - 18, y), 8)

    if tekme > 0:
        uzunluk = 25 + 55 * tekme / TEKME_SURE
        ayak = (x + uzunluk, y - 45)
    else:
        ayak = (x + 18, y)
    pygame.draw.line(ekran, renk, (x, y - 60), ayak, 8)
    pygame.draw.circle(ekran, ten, (int(ayak[0]), int(ayak[1])), 7)

    pygame.draw.line(ekran, renk, (x, y - 60), (x, y - 120), 10)

    pygame.draw.circle(ekran, ten, (x, y - 140), 20)
    pygame.draw.circle(ekran, (20, 20, 20), (x + 8, y - 144), 3)

    pygame.draw.line(ekran, renk, (x, y - 110), (x - 20, y - 85), 7)

    if yumruk > 0:
        uzunluk = 25 + 45 * yumruk / YUMRUK_SURE
        el = (x + uzunluk, y - 105)
    else:
        el = (x + 25, y - 95)
    pygame.draw.line(ekran, renk, (x, y - 110), el, 7)
    pygame.draw.circle(ekran, ten, (int(el[0]), int(el[1])), 9)


def canavar_ciz(x, y, sarsinti):
    renk = (200, 60, 60) if sarsinti == 0 else (255, 200, 200)
    pygame.draw.ellipse(ekran, renk, (x - 45, y - 110, 90, 110))
    boynuz = (240, 230, 200)
    pygame.draw.polygon(ekran, boynuz, [(x - 35, y - 95), (x - 25, y - 135), (x - 12, y - 100)])
    pygame.draw.polygon(ekran, boynuz, [(x + 35, y - 95), (x + 25, y - 135), (x + 12, y - 100)])
    pygame.draw.circle(ekran, (255, 255, 255), (x - 15, y - 70), 9)
    pygame.draw.circle(ekran, (255, 255, 255), (x + 15, y - 70), 9)
    pygame.draw.circle(ekran, (20, 20, 20), (x - 18, y - 70), 4)
    pygame.draw.circle(ekran, (20, 20, 20), (x + 12, y - 70), 4)
    pygame.draw.rect(ekran, (60, 10, 10), (x - 22, y - 40, 44, 14))
    for i in range(4):
        pygame.draw.polygon(
            ekran,
            (255, 255, 255),
            [(x - 22 + i * 11, y - 40), (x - 16 + i * 11, y - 28), (x - 11 + i * 11, y - 40)],
        )


def alev_ciz(x, y, sayac):
    if sayac <= 0:
        return
    for i in range(4):
        px = int(x + i * 14)
        py = int(y + random.randint(-5, 5))
        dis_yaricap = max(6, 18 - i * 3)
        ic_yaricap = max(3, dis_yaricap - 6)
        pygame.draw.circle(ekran, (255, 110, 20), (px, py), dis_yaricap)
        pygame.draw.circle(ekran, (255, 230, 80), (px, py), ic_yaricap)


def saldir(ad, hasar_min, hasar_max):
    global canavar_can, oyuncu_can, mesaj, bitti, canavar_sarsinti
    global alev_sayac, alev_hasar_verildi, canavar_bekleme

    if alev_sayac > 0 or canavar_bekleme > 0:
        return

    hasar = random.randint(hasar_min, hasar_max)
    canavar_can -= hasar
    canavar_sarsinti = 10
    mesaj = f"{ad}: {hasar} hasar verdin."

    if canavar_can <= 0:
        canavar_can = 0
        mesaj = "Canavar yendin!!!"
        bitti = True
    else:
        canavar_bekleme = CANAVAR_GECIKME
        alev_hasar_verildi = False


calisiyor = True
while calisiyor:
    for olay in pygame.event.get():
        if olay.type == pygame.QUIT:
            calisiyor = False

        if olay.type == pygame.KEYDOWN and not bitti:
            if olay.key == pygame.K_SPACE:
                tekme_sayac = TEKME_SURE
                saldir("Tekme", 6, 9)
            elif olay.key == pygame.K_f:
                yumruk_sayac = YUMRUK_SURE
                saldir("Yumruk", 4, 8)

    if canavar_bekleme > 0 and not bitti:
        canavar_bekleme -= 1
        if canavar_bekleme == 0:
            alev_sayac = ALEV_SURE
            alev_x = float(CANAVAR_BASLANGIC_X - 25)
            alev_y = float(ZEMIN_Y - 33)

    if alev_sayac > 0 and not bitti:
        alev_x -= 16
        alev_sayac -= 1

        if not alev_hasar_verildi and alev_x <= DOVUSCU_X + 45:
            alev_hasar_verildi = True
            oyuncu_can -= CANAVAR_HASAR
            if oyuncu_can <= 0:
                oyuncu_can = 0
                mesaj = "Alev seni yaktı! Kaybettin..."
                bitti = True
            else:
                mesaj = f"Canavar ağzından alev çıkardı! -{CANAVAR_HASAR} can."

    ekran.fill((30, 30, 45))
    pygame.draw.rect(ekran, (60, 50, 70), (0, ZEMIN_Y, 800, 70))

    dovuscu_ciz(DOVUSCU_X, ZEMIN_Y, yumruk_sayac, tekme_sayac)
    canavar_x = CANAVAR_BASLANGIC_X + (random.randint(-4, 4) if canavar_sarsinti > 0 else 0)
    canavar_ciz(canavar_x, ZEMIN_Y, canavar_sarsinti)
    alev_ciz(alev_x, alev_y, alev_sayac)

    ekran.blit(kucuk_font.render("Sen", True, (230, 230, 230)), (105, 165))
    ekran.blit(kucuk_font.render("Canavar", True, (230, 230, 230)), (545, 165))
    can_cubugu(105, 190, oyuncu_can, OYUNCU_MAX_CAN)
    can_cubugu(545, 190, canavar_can, CANAVAR_MAX_CAN)

    ekran.blit(font.render(mesaj, True, (240, 240, 240)), (30, 30))

    if yumruk_sayac > 0:
        yumruk_sayac -= 1
    if tekme_sayac > 0:
        tekme_sayac -= 1
    if canavar_sarsinti > 0:
        canavar_sarsinti -= 1

    pygame.display.flip()
    saat.tick(60)

pygame.quit()

