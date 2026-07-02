import pgzrun  # DÜZELTME 1: En üstte bu olmalı

# Ayarlar
WIDTH = 600
HEIGHT = 327
TITLE = "Clicker Game"
FPS = 30

# Nesneler
background = Actor('bg')
enemy = Actor('teamm_1', (70, 180))
bonuss_1 = Actor("bonus", (150, 40))
bonuss_2 = Actor("bonus", (400, 40))
button_menu = Actor("bonus", (300, 280))
button_game = Actor("bonus", (200, 180))
button_gallery = Actor("bonus", (400, 180))
win = Actor('winn')

# collection
button_menu_2 = Actor('bonus', (300, 280))
enemy_gallery = Actor('teamm_1', (80, 180))
enemy_2 = Actor('teamm_2', (190, 180))
enemy_3 = Actor('teamm_3', (300, 180))
enemy_4 = Actor('teamm_4', (420, 180))
enemy_5 = Actor('teamm_5', (530, 180))

# Değişkenler
count = 0
damage = 1
hp = 50
price1 = 15
price2 = 200
mode = 'menu'

# Grafikleri çizdirme
def draw():
    global hp, mode, count, price1, price2
    if mode =='game':
        background.draw()
        enemy.draw()
        # DÜZELTME 2: Sayıları str() içine aldık
        screen.draw.text(str(hp), center=(enemy.x, enemy.y - 75), color="#DC143C", fontsize = 30, background="#FFE4B5")
        screen.draw.text(str(count), center=(570, 30), color="black", fontsize = 30)
        
        bonuss_1.draw()
        screen.draw.text("2 damage/2 second", center=(150, 30), color="black", fontsize = 20)
        screen.draw.text(str(price1), center=(150, 55), color="black", fontsize = 20)
        
        bonuss_2.draw()
        screen.draw.text("5 points/2 second", center=(400, 30), color="black", fontsize = 20)
        screen.draw.text(str(price2), center=(400, 55), color="black", fontsize = 20)
        
        if hp <= 0 and enemy.image == 'teamm_1':
            hp = 100
            enemy.image = 'teamm_2'
            enemy.x = 180
        elif hp <= 0 and enemy.image == 'teamm_2':
            hp = 200
            enemy.image = 'teamm_3'
            enemy.x = 300
        elif hp <= 0 and enemy.image == 'teamm_3':
            hp = 350
            enemy.image = 'teamm_4'
            enemy.x = 400
        elif hp <= 0 and enemy.image == 'teamm_4':
            hp = 500
            enemy.image = 'teamm_5'
            enemy.x = 530
        elif hp <= 0 and enemy.image == 'teamm_5':
            win.draw()
            screen.draw.text("You beaten all opponent", center=(300, 100), color="white", fontsize = 24)
            button_menu.draw()
            screen.draw.text("Back to the Menu", center=(300, 270), color="black", fontsize = 20)
            mode="win"
    elif mode == 'menu':
        win.draw()
        button_game.draw()
        screen.draw.text("PLAY", center=(200, 170), color="black", fontsize = 20)
        button_gallery.draw()
        screen.draw.text("GALLERY", center=(400, 170), color="black", fontsize = 20)
    elif mode == 'collection':
        background.draw()
        enemy_gallery.draw()
        enemy_2.draw()
        enemy_3.draw()
        enemy_4.draw()
        enemy_5.draw()
        button_menu_2.draw()
        screen.draw.text("Back to the Menu", center=(300, 270), color="black", fontsize = 20)
    elif mode == 'win':
        win.draw()
        screen.draw.text("You beaten all opponents", center=(300, 165), color="black", fontsize = 20)
        button_menu.draw()
        screen.draw.text("Back to the Menu", center=(300, 270), color="black", fontsize = 20)

def for_bonuss_1():
    global hp
    hp -= 1

def for_bonuss_2():
    global count
    count += 5

def on_mouse_down(button, pos):
    global count, damage, hp, price1, price2, mode
    if button == mouse.LEFT:
        if mode == 'game':
            if enemy.collidepoint(pos):
                count += 1
                hp -= damage
                enemy.y = 220
                animate(enemy, tween='bounce_end', duration=0.5, y=180)
            elif bonuss_1.collidepoint(pos):
                if count >= price1:
                    schedule_interval(for_bonuss_1, 2)
                    count -= price1
                    price1 *= 2
            elif bonuss_2.collidepoint(pos):
                if count >= price2:
                    schedule_interval(for_bonuss_2, 2)
                    count -= price2
                    price2 *= 2 
        elif mode == 'win':
            if button_menu.collidepoint(pos):
                hp=50
                enemy.image="teamm_1"
                enemy.x=70
                mode = 'menu'
        elif mode == 'menu':
            if button_game.collidepoint(pos):
                mode = 'game'
            elif button_gallery.collidepoint(pos):
                mode = 'collection'
        elif mode == 'collection':
            if button_menu_2.collidepoint(pos):
                mode = 'menu'

pgzrun.go() # DÜZELTME 3: En sonda bu olmalı
