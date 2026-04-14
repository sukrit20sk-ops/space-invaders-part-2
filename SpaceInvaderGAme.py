import math
import random
import pygame



pygame.init()
screen = pygame.display.set_mode((800, 500))
background = pygame.image.load("BACKG.png")
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("ufoo.png")
pygame.display.set_icon(icon)
PlayerImg = pygame.image.load("P.png")
playerx = 370
playery = 480
playerx_change = 0
EnemyImg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_of_enemies = 10

for i in range(num_of_enemies):
    EnemyImg.append(pygame.image.load("E.png"))
    enemyx.append(random.randint(0, 735))
    enemyy.append(random.randint(50, 150))
    enemyx_change.append(5)
    enemyy_change.append(50)
bulletIMG = pygame.image.load("GUN.png")
bulletx = 0
bullety = 480
bullety_change = 10
bullet_state = "ready"

score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
textx = 10
testy = 10
over_font = pygame.font.Font("freesansbold.ttf", 64)
def show_score(x,y):
    score = font.render("Score: " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x,y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
def player(x, y):
    screen.blit(PlayerImg, (x, y))
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletIMG, (x + 16, y + 10))
def enemy(x, y, i):
    screen.blit(EnemyImg[i], (x, y))
def isCollision(enemyx, enemyy, bulletx, bullety):
    distance = math.sqrt(math.pow(enemyx - bulletx, 2) + math.pow(enemyy - bullety, 2))
    if distance < 27:
        return True
    return False
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerx_change = -5
            if event.key == pygame.K_RIGHT:
                playerx_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "Ready":
                bulletx = playerx
                fire_bullet(bulletx, bullety)
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerx_change = 0
    playerx += playerx_change
    if playerx <= 0:
        playerx = 0
    elif playerx >= 736:
        playerx = 736
    for i in range(num_of_enemies):
        if enemyy[i] > 440:
            for j in range(num_of_enemies):
                enemyy[j] = 2000
            game_over_text()
            break
        enemyx[i] += enemyx_change[i]
        if enemyx[i] <= 0:
            enemyx_change[i] = 5
            enemyy[i] += enemyy_change[i]
        elif enemyx[i] >= 736:
            enemyx_change[i] = -5
            enemyy[i] += enemyy_change[i]
        collision = isCollision(enemyx[i], enemyy[i], bulletx, bullety)
        if collision:
            bullety = 480
            bullet_state = "Ready"
            score_value += 1
            enemyx[i] = random.randint(0, 735)
            enemyy[i] = random.randint(50, 150)
        enemy(enemyx[i], enemyy[i], i)
    if bullety <= 0:
        bullety = 480
        bullet_state = "Ready"
    if bullet_state == "fire":
        fire_bullet(bulletx, bullety)
        bullety -= bullety_change
    player(playerx, playery)
    show_score(textx, testy)

    pygame.display.update()
