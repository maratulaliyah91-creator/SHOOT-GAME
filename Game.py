from pygame import *
from random import randint
from time import time as timer
# membuat jendela permainan:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('Last Order Standing')
background = transform.scale(image.load('OIP (35).jpeg'), (win_width, win_height))
#membuat text
font.init()
font1 = font.Font(None, 32)
font2 = font.Font(None,70)
font3 = font.Font(None, 70)
# membuat musik
mixer.init()
mixer.music.load('ORDER.mp3')
mixer.music.play()  
# template karakter
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))    
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
# template player
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('pizza.png', self.rect.centerx, self.rect.top, 50,50,20)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed # membuat ufo bergerak
        global lose
        if self.rect.y > win_height: # untuk ufo bergerak kebawah, kita kasih batas
            self.rect.x = randint(80, win_width-80) # muncul secara acak
            self.rect.y = 0 # untuk monster menghilang
            lose += 1 # menghitung missed

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

# penghitung
lose = 0
score = 0
elliots = Player('OIP (33).jpeg', 20, 420, 65, 65, 10)
coolkids = sprite.Group() # group monster
bullets = sprite.Group()
minions = sprite.Group()
for i in range(1, 6):
    coolkid = Enemy('OIP (34).jpeg', randint(80, win_width-80), -40, 65, 65, randint(1, 10))
    coolkids.add(coolkid)

for i in range(1, 6):
    minion = Enemy('pizz.png', randint(80, win_width-80), -40, 65, 65, randint(1, 4))
    minions.add(minion)
clock = time.Clock()
FPS = 60
num_fire = 0
rel_time = False
run = True
finish = False 
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire <= 5 and rel_time == False:
                    num_fire +=1
                    elliots.fire()
                if num_fire > 5 and rel_time == False:
                    last_time = timer()
                    rel_time = True
    if not finish:
        window.blit(background,(0, 0))
        coolkids.draw(window)
        coolkids.update()
        if score >= 10:
            minions.draw(window)
            minions.update()
        elliots.reset()
        elliots.update()                   
        bullets.draw(window)
        bullets.update()
        text_lose = font1.render('UR MISSED:' + str(lose), 1, (255, 0, 0))
        window.blit(text_lose, (10, 20))
        text_win = font1.render('UR ORDER:' + str(score), 1, (255, 0, 0))
        window.blit(text_win, (10, 40))
        if rel_time == True :
            now_time = timer()
            if now_time - last_time < 2:
                reload = font2.render('taking pizza....', 1, (220, 0, 0))
                window.blit(reload, (250, 450))
            else:
                num_fire = 0
                rel_time = False 
        collides = sprite.groupcollide(bullets, coolkids, True, True) 
        for c in collides:
            score += 1
            coolkid = Enemy('OIP (34).jpeg', randint(80, win_width-80), -40, 65, 65, randint(1, 6)) 
            coolkids.add(coolkid)
        if lose >= 40 or sprite.spritecollide(elliots, coolkids, False) or sprite.spritecollide(elliots, minions, False):
            lose = font2.render('YOU FAIL', 1, (220, 0, 0))
            window.blit(lose, (300, 250))
            finish = True
        if score >= 20:
            win_text = font2.render('YOU SUCCES', True, (0, 220, 0))
            rect = win_text.get_rect(center=(400, 300))
            window.blit(win_text, rect)
            finish = True

    display.update()
    clock.tick(FPS)

