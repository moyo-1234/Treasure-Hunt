import pygame
import random
import time
pygame.init()
WIDTH = 500
HEIGHT = 500
run = True
font = pygame.font.SysFont("Comfortaa",30)
starttime = time.time()
bg = pygame.image.load("C:/Users/femia/Desktop/python_game_dev/Pro Game dev/PirateShip.jpg")
bg = pygame.transform.scale(bg,(500,500))
Screen = pygame.display.set_mode((WIDTH,HEIGHT))
Score = 0
class pira(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/femia/Desktop/python_game_dev/Pro Game dev/Pirate.png")
        self.image = pygame.transform.scale(self.image,(50,70))
        self.rect = self.image.get_rect()

pira1 = pira()
allsprites = pygame.sprite.Group()
allsprites.add(pira1)
class cannonball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/femia/Desktop/python_game_dev/Pro Game dev/cannonball.png")
        self.image = pygame.transform.scale(self.image,(30,30))
        self.rect = self.image.get_rect()

notmoney = pygame.sprite.Group()
for i in range(10):
    cannon1 = cannonball()
    cannon1.rect.x = random.randint(0,460)
    cannon1.rect.y = random.randint(0,440)
    allsprites.add(cannon1)
    notmoney.add(cannon1)

class money(pygame.sprite.Sprite):
    def __init__(self,img):       
        super().__init__()
        self.image = pygame.image.load(img)
        self.image = pygame.transform.scale(self.image,(30,30))
        self.rect = self.image.get_rect()

mone = ["C:/Users/femia/Desktop/python_game_dev/Pro Game dev/ring.png","C:/Users/femia/Desktop/python_game_dev/Pro Game dev/coin.png"]
mon = pygame.sprite.Group()

for i in range(20):
    money1 = money(random.choice(mone))
    money1.rect.x = random.randint(0,460)
    money1.rect.y = random.randint(0,440)
    allsprites.add(money1)
    mon.add(money1)





clock = pygame.time.Clock()



while run:
    for i in pygame.event.get():
        if i .type == pygame.QUIT:
            run = False
    Screen.blit(bg,(0,0))
    allsprites.draw(Screen)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        if pira1.rect.y > 0:
            pira1.rect.y = pira1.rect.y - 1            
    if keys[pygame.K_LEFT]:
        if pira1.rect.x > 0:
            pira1.rect.x = pira1.rect.x - 1
    if keys[pygame.K_DOWN]:
        if pira1.rect.y < 440:
            pira1.rect.y = pira1.rect.y + 1
    if keys[pygame.K_RIGHT]:
        if pira1.rect.x < 455:
            pira1.rect.x = pira1.rect.x + 1
    collideR = pygame.sprite.spritecollide(pira1,mon,True)
    collideN = pygame.sprite.spritecollide(pira1,notmoney,True)
    for i in collideR:
        Score = Score + 1
    for i in collideN:
        Score = Score - 2
    ScoreText = font.render("Score:"+str(Score),1,"red")
    Screen.blit(ScoreText,(420,30))
    clock.tick(30)
    TimeElapsed = time.time() - starttime
    if TimeElapsed >= 60:
        if Score > 10:
            Win = font.render("You Won",1,"gold")
            Screen.blit(Win,(230,230))
        else:
            Lose = font.render("You Lost",1,"red")
            Screen.blit(Lose,(230,230))
    else:
        Time = font.render("Time Left:"+str(60- int(TimeElapsed)),1,"light blue")
        Screen.blit(Time,(350,50))
    pygame.display.update()
    
    pygame.display.update()
