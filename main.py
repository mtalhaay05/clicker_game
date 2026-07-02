#pgzero

WIDTH = 600
HEIGHT = 327

TITLE = "Clicker Footboss"
FPS = 30

# Nesneler
background = Actor('bg')
enemy = Actor('teamm_1', (70, 180))
bonuss_1 = Actor("bonuss", (150, 40))
bonuss_2 = Actor("bonuss", (400, 40))
button_menu = Actor("bonuss", (300, 280))
button_game = Actor("bonuss", (200, 180))
button_gallery = Actor("bonuss", (400, 180))
win = Actor('winn')

# collection
button_menu_2 = Actor('bonuss', (300, 280))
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
    global hp, mode
    if mode =='game':
        background.draw()
        enemy.draw()
        screen.draw.text(hp, center=(enemy.x, enemy.y - 75), color="#DC143C", fontsize = 30, background="#FFE4B5")
        screen.draw.text(count, center=(570, 30), color="black", fontsize = 30)
        # bonusslar
        bonuss_1.draw()
        screen.draw.text("2 damage/2 second", center=(150, 30), color="black", fontsize = 20)
        screen.draw.text(price1, center=(150, 55), color="black", fontsize = 20)
        bonuss_2.draw()
        screen.draw.text("5 points/2 second", center=(400, 30), color="black", fontsize = 20)
        screen.draw.text(price2, center=(400, 55), color="black", fontsize = 20)
        # Çizim koşulları
        if  hp <= 0 and enemy.image == 'teamm_1':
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
        # Zafer ekranı
        elif hp <= 0 and enemy.image == 'teamm_5':
            win.draw()
            screen.draw.text("You beaten all opponent", center=(300, 100), color="white", fontsize = 24)
            button_menu.draw()
            screen.draw.text("Back to the Menu", center=(300, 270), color="black", fontsize = 20)
            mode="win"
    elif mode == 'menu':
        win.draw()
        # Menü butonları
        button_game.draw()
        screen.draw.text("PLAY", center=(200, 170), color="black", fontsize = 20)
        button_gallery.draw()
        screen.draw.text("GALLERY", center=(400, 170), color="black", fontsize = 20)
    
    elif mode == 'collection':
        background.draw()
        # Canavar collectionu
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
# bonuss fonksiyonları
def for_bonuss_1():
    global hp
    hp -= 1

def for_bonuss_2():
    global count
    count += 5


# Tıklamaları işleme
def on_mouse_down(button, pos):
    global count, damage, hp, price1, price2, mode
    if button == mouse.LEFT:
        
        if mode == 'game':
            # Nesneye tıklama
            if enemy.collidepoint(pos):
                count += 1
                hp -= damage
                enemy.y = 220
                animate(enemy, tween='bounce_end', duration=0.5, y=180)
            # bonuss_1 butonu üzerine tıklama     
            elif bonuss_1.collidepoint(pos):
                if count >= price1:
                    schedule_interval(for_bonuss_1, 2)
                    count -= price1
                    price1 *= 2
            # bonuss_2 butonu üzerine tıklama  
            elif bonuss_2.collidepoint(pos):
                if count >= price2:
                    schedule_interval(for_bonuss_2, 2)
                    count -= price2
                    price2 *= 2 
        elif mode == 'win':
            # 'Menüye geri dön!' butonu üzerine tıklama
            if button_menu.collidepoint(pos):
                hp=50
                enemy.image="teamm_1"
                enemy.x=70
                mode = 'menu'
        elif mode == 'menu':
            # 'Oyna' butonu üzerine tıklama
            if button_game.collidepoint(pos):
                mode = 'game'
            # 'collection' butonu üzerine tıklama
            elif button_gallery.collidepoint(pos):
                mode = 'collection'
        elif mode == 'collection':
            # 'Menüye geri dön!' butonu üzerine tıklama
            if button_menu_2.collidepoint(pos):
                mode = 'menu'
        