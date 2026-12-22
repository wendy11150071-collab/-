import pygame
import random #亂數
import os #圖
import tkinter as tk
from tkinter import messagebox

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
background_img = pygame.image.load(os.path.join("自主學習","img", "background.png")).convert()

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

#載入音樂
eat_sound = pygame.mixer.Sound(os.path.join("自主學習","sound", "eat.wav"))
pygame.mixer.music.load(os.path.join("自主學習","sound", "background.ogg"))
pygame.mixer.music.set_volume(0.5)

#文字
#font_name = pygame.font.match_font('arial') #引入字體
font_name = os.path.join("自主學習","font.ttf")
def draw_text(surf, text, size, x, y): #把文字寫到畫面上 (寫在甚麼平面上,文字,文字大小,座標)
    font = pygame.font.Font(font_name, size) #文字物件(傳入字體與大小)
    text_surface = font.render(text, True, BLACK) #把文字物件渲染(render)出來 True就是要用anti arius
    text_rect = text_surface.get_rect() #文字定位
    text_rect.centerx = x #定位在傳進來的x
    text_rect.top = y #定位在傳進來的y
    surf.blit(text_surface, text_rect) #把文字畫出來

def draw_init(): #初始畫面顯示
    screen.fill(WHITE)
    draw_text(screen,'小恐龍吃雞腿',72, WIDE/2, 200)
    draw_text(screen,'按上下左右鍵控制小恐龍吃雞腿並躲避石頭攻擊',25, WIDE/2, 400)
    draw_text(screen,'被石頭打到十次，遊戲結束',25, WIDE/2, 500)
    draw_text(screen,'按空白鍵開始遊戲!',30, WIDE/2, HIGHT*3/4)
    pygame.display.update()
    waiting = True
    while waiting:
        pygame.event.pump()
        clock.tick(FPS) #1秒鐘之內最多執行十次，tick裡面的數字被稱為FPS(frames per second)，一秒最多執行次數
        #取得輸入
        for event in pygame.event.get(): #pygame的所有事件
            if event.type == pygame.QUIT: #事件類型是否等於關閉遊戲
                pygame.quit() #視窗關閉
                return True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    waiting = False
                    return False

def show_game_over(score):
    tk_root = tk.Tk()
    tk_root.withdraw()
    retry = messagebox.askyesno("遊戲結束", f"你的分數是{score}分\n要在玩一次嗎?")
    tk_root.destroy()
    return retry

def draw_health(surf, hp, x, y):
    if hp < 0:
        hp = 0
    BAR_LENGTH = 500 # 生命條長度
    BAR_HEIGHT = 30 # 生命條寬度
    fill = (hp/100)*BAR_LENGTH #要填滿的血量
    outline_rect = pygame.Rect(x, y, BAR_LENGTH ,BAR_HEIGHT) #生命條外框 畫的位置+長寬
    fill_rect = pygame.Rect(x, y, fill, BAR_HEIGHT) #填充生命條
    pygame.draw.rect(surf, GREEN, fill_rect) #把矩形畫出 畫在什麼平面，填充顏色，填充甚麼(實心)
    pygame.draw.rect(surf, BLACK, outline_rect, 2) #(外框)
    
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
        self.speed = 5 #自訂變數 控制圖片移動速度
        self.radius = 35
        self.health = 100 #生命條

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
        self.radius = int(self.rect.width*0.3 /2)
       
class Rock(pygame.sprite.Sprite):
    def __init__(self): #初始設定
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(rock_img,((100,100)))
        self.rect = self.image.get_rect()
        self.radius = int(self.rect.width*0.5 /2)
        self.rect.x = random.randrange(20, WIDE - self.rect.width-20)
        self.rect.y = random.randrange(-180,-100)
        self.speedy = random.randrange(2, 10)
        self.speedx = random.randrange(-3, 3)
    def update(self):
        self.rect.y += self.speedy
        self.rect.x += self.speedx
        if self.rect.top > HIGHT or self.rect.left >WIDE or self.rect.right < 0: #若石頭超出視窗底部 則重置
            self.rect.x = random.randrange(0, WIDE - self.rect.width) 
            self.rect.y = random.randrange(-100, -40) 
            self.speedy = random.randrange(2, 10) 
            self.speedx = random.randrange(-3, 3) 

pygame.mixer.music.play(-1)
#遊戲迴圈
show_init = True #初始畫面顯示
running = True
while running:
    if show_init:
        pygame.event.clear()
        close = draw_init()
        if close:
            break
        show_init = False

        all_sprites = pygame.sprite.Group()
        player = Player()
        all_sprites.add(player)
        chis = pygame.sprite.Group() #群組
        for i in range(5):
            c = Chi()
            all_sprites.add(c)
            chis.add(c)
        rocks = pygame.sprite.Group()

        for i in range(5):
            r = Rock()
            all_sprites.add(r)
            rocks.add(r)
        score = 0

    clock.tick(FPS) #1秒鐘之內最多執行十次，tick裡面的數字被稱為FPS(frames per second)，一秒最多執行次數
    #取得輸入
    for event in pygame.event.get(): #pygame的所有事件
        if event.type == pygame.QUIT: #事件類型是否等於關閉遊戲
            running = False

    #更新遊戲
    all_sprites.update() #執行群組裡每個物件的更新
    hits = pygame.sprite.spritecollide(player, chis , True, pygame.sprite.collide_circle)
    for hit in hits:
        eat_sound.play()
        score += 1
        c = Chi()
        all_sprites.add(c)
        chis.add(c)

    hits2 = pygame.sprite.spritecollide(player, rocks, True,pygame.sprite.collide_circle)
    for hit in hits2:
        r = Rock()
        all_sprites.add(r)
        rocks.add(r)
        player.health -= 10
        if player.health <= 0:
            player.health = 0
            
            # 先顯示最後的血量
            screen.fill(WHITE)
            screen.blit(background_img, (0,0))
            all_sprites.draw(screen)
            draw_health(screen, player.health, 5, 750)
            draw_text(screen, f"分數:{score}", 30, WIDE/2, 10)
            pygame.display.update()
            

            sh = show_game_over(score)
            if sh == True:
                show_init = True
            else:
                running = False
            

    #顯示畫面
    screen.fill(WHITE) #畫面顏色，輸入三個數值分別代表R G B
    screen.blit(background_img, (0,0))
    all_sprites.draw(screen) #把all_sprites裡的東西畫到畫面上
    draw_health(screen, player.health, 5, 750)
    draw_text(screen, f"分數:{score}", 30, WIDE/2, 10)
    pygame.display.update() #視窗畫面更新

pygame.quit() #遊戲關閉import pygame