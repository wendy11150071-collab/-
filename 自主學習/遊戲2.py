import pygame
import random
import os

WIDE = 700
HIGHT = 800
FPS = 60
WHITE = (255,255,255)
GREEN = (0, 255, 0)
BLACK = (0,0,0)

#遊戲初始化and創建視窗
pygame.init() #pygame出始化
screen = pygame.display.set_mode((WIDE, HIGHT)) #螢幕大小
clock = pygame.time.Clock() #對時間的管理操控
pygame.display.set_caption("小恐龍")

#載入圖片
chi_img = pygame.image.load(os.path.join("自主學習","img", "chi.png")).convert_alpha()
rock_img = pygame.image.load(os.path.join("自主學習","img", "rock.png")).convert_alpha()

d_anim = {}
d_anim['rg'] = []
d_anim['lf'] = []
d_anim['dn'] = []
d_anim['up'] = []

for i in range(24): #把七張圖片載入列表
    d_img =pygame.image.load(os.path.join("自主學習","img", f"d{i}.png")).convert_alpha()
    if 0 <= i <= 5:
        d_anim['rg'].append(pygame.transform.scale(d_img, (100,90)))
    elif 6 <= i <=11:
        d_anim['lf'].append(pygame.transform.scale(d_img, (100,90)))
    elif 12 <= i <= 17:
        d_anim['dn'].append(pygame.transform.scale(d_img, (100,90)))
    elif 18 <= i <= 23:
        d_anim['up'].append(pygame.transform.scale(d_img, (100,90)))


class Player(pygame.sprite.Sprite):
    def __init__(self): #初始設定
        pygame.sprite.Sprite.__init__(self)
        self.di = 'rg'#方向
        self.frame = 0 #更新到第幾張
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50 #幾毫秒換圖

        self.image = d_anim[self.di][self.frame]
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDE / 2
        self.rect.centery = HIGHT/2
        self.speed = 2 #自訂變數 控制圖片移動速度
        self.redius = 1

    def update(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_RIGHT]: #右鍵是否被按
            self.rect.x += self.speed
            self.di ='rg'
        if key_pressed[pygame.K_LEFT]:
            self.rect.x -= self.speed
            self.di ='lf'
        if key_pressed[pygame.K_DOWN]:
            self.rect.y += self.speed
            self.di ='dn'
        if key_pressed[pygame.K_UP]:
            self.rect.y -= self.speed
            self.di ='up'

        #擋牆:
        if self.rect.right > WIDE:
            self.rect.right = WIDE
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.bottom > HIGHT:
            self.rect.bottom = HIGHT
        if self.rect.top < 0:
            self.rect.top = 0
        
       
        now = pygame.time.get_ticks()
        if now - self.last_update >= self.frame_rate:
            self.last_update = now
            self.frame = (self.frame + 1) % len(d_anim[self.di])
       
        self.image = d_anim[self.di][self.frame]
        center = self.rect.center #重新定位
        self.rect = self.image.get_rect()
        self.rect.center = center

class Chi(pygame.sprite.Sprite):
    def __init__(self): #初始設定
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(chi_img,((40,60)))
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(20, WIDE - self.rect.width-20)
        self.rect.y = random.randrange(20, 750)
        self.radius = 2

class Rock(pygame.sprite.Sprite):
    def __init__(self): #初始設定
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(rock_img,((40,60)))
        self.rect = self.image.get_rect()
        self.radius = 3
        #self.radius = int(self.rect.width/2)
        self.rect.x = random.randrange(20, WIDE - self.rect.width-20)
        self.rect.y = random.randrange(20, 750)


all_sprites = pygame.sprite.Group()
player = Player()
all_sprites.add(player)
chis = pygame.sprite.Group() #群組
for i in range(5):
    c = Chi()
    all_sprites.add(c)
    chis.add(c)

#遊戲迴圈
running = True
while running:
    clock.tick(FPS) #1秒鐘之內最多執行十次，tick裡面的數字被稱為FPS(frames per second)，一秒最多執行次數
    #取得輸入
    for event in pygame.event.get(): #pygame的所有事件
        if event.type == pygame.QUIT: #事件類型是否等於關閉遊戲
            running = False

    #更新遊戲
    all_sprites.update() #執行群組裡每個物件的更新
    hits = pygame.sprite.spritecollide(player, chis , True,pygame.sprite.collide_circle)
    for hit in hits:
        c = Chi()
        all_sprites.add(c)
        chis.add(c)


    #顯示畫面
    screen.fill(WHITE) #畫面顏色，輸入三個數值分別代表R G B
    all_sprites.draw(screen) #把all_sprites裡的東西畫到畫面上
    pygame.display.update() #視窗畫面更新

pygame.quit() #遊戲關閉import pygame