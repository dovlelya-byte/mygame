from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QHBoxLayout, QVBoxLayout
import json
import os
import pygame
import threading

app = QApplication([])

window = QWidget()
win_shop = QWidget()
win_shop.resize(700, 400)
window.resize(1800, 600)

win_shop.setWindowTitle('Кликер')
window.setWindowTitle('Кликер')

pygame.init()
catmeme1 = pygame.transform.scale(pygame.image.load('cat_meme1.png'), (150, 150))
karakal = pygame.transform.scale(pygame.image.load('karakal.png'), (150, 150))

window.setStyleSheet("QWidget{background-image:url(bg.png); background-repeat:no-repeat; background-position:center; background-size:100% 100%;}")
win_shop.setStyleSheet("QWidget{background-image:url(magaz.jpg); background-repeat:no-repeat; background-position:center; background-size:100% 100%;}")

play = QPushButton('Играть')
shop = QPushButton('Магазин')

play.setFixedSize(220, 50)
shop.setFixedSize(220, 50)

play.setStyleSheet("QPushButton{color:white;}")
shop.setStyleSheet("QPushButton{color:white;}")

x2click = QPushButton('х2 Клики (50)')
x2click2 = QPushButton('х4 Клики (200)')
x2click2.hide()
ochki_obn = QPushButton('Обновить очки')
autoclick = QPushButton('АвтоКликер(400)')
autoclickx2 = QPushButton('АвтоКликер x2(800)')
autoclickx2.hide()

x2click.setFixedSize(220, 50)
x2click2.setFixedSize(220, 50)
autoclick.setFixedSize(220, 50)
autoclickx2.setFixedSize(220, 50)

main_line = QVBoxLayout()
main2_line = QVBoxLayout()

line1 = QHBoxLayout()
line2 = QHBoxLayout()
line3 = QHBoxLayout()
linev1 = QHBoxLayout()
linev2 = QHBoxLayout()

linev1.addWidget(play)
linev2.addWidget(shop)

main_line.addLayout(linev1)
main_line.addLayout(linev2)
main2_line.addLayout(line1)
main2_line.addLayout(line2)
main2_line.addLayout(line3)

SAVE_FILE = "save.json"

def load_data():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {
                "score": data.get("score", 0),
                "x2": data.get("x2", False),
                "autoclicker_nox2": data.get("autoclicker_nox2", False),
                "autoclicker_x2": data.get("autoclicker_x2", False),
                "x2_2": data.get("x2_2", False)
            }
    return {"score": 0, "x2": False, "autoclicker_nox2": False, "autoclicker_x2": False, "x2_2": False}

def save_data(score, x2, autoclicker_nox2, autoclicker_x2, x2_2):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump({
            "score": score,
            "x2": x2,
            "autoclicker_nox2": autoclicker_nox2,
            "autoclicker_x2": autoclicker_x2,
            "x2_2": x2_2
        }, f)

data = load_data()
klical = data["score"]
x2 = data["x2"]
x2_2 = data["x2_2"]
autoclicker_nox2 = data["autoclicker_nox2"]
autoclicker_x2 = data["autoclicker_x2"]

if x2:
    x2click2.show()
    x2click.setText("х2 Клики (Купленно)")
    x2click.hide()
if autoclicker_nox2:
    autoclick.hide()
    autoclickx2.show()
    autoclick.setText("АвтоКликер (Куплено)")
if autoclicker_x2:
    autoclickx2.setText("АвтоКликер x2 (Куплено)")
if x2_2:
    x2click2.setText("х4 Клики (Купленно)")

schet = QLabel(f'Накликал: {klical}')

def playing():
    global klical, x2, x2_2

    pygame.font.init()
    my_font = pygame.font.Font('oo.ttf', 30)
    back = pygame.transform.scale(pygame.image.load('magaz.jpg'), (700, 500))
    window_pygame = pygame.display.set_mode((700, 500))
    pygame.display.set_caption('Кликер')

    can_click = True
    run = True
    clock = pygame.time.Clock()
    auto_delay = 400
    last_auto_time = pygame.time.get_ticks()

    while run:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                run = False
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and can_click:
                klical += 1
                if x2:
                    klical += 1
                if x2 and x2_2:
                    klical += 2
                can_click = False
                save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)
            if e.type == pygame.MOUSEBUTTONUP:
                can_click = True

        if autoclicker_nox2:
            current_time = pygame.time.get_ticks()
            if current_time - last_auto_time >= auto_delay:
                klical += 1
                if autoclicker_x2:
                    klical += 1
                last_auto_time = current_time
                save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)

        window_pygame.blit(back, (0, 0))
        if autoclicker_nox2:
            window_pygame.blit(catmeme1, (150, 150))
        if autoclicker_x2:
            window_pygame.blit(karakal, (400, 300))
        text = my_font.render(f'Счёт: {klical}', True, (112, 128, 144))
        window_pygame.blit(text, (0, 20))
        pygame.display.update()
        clock.tick(60)

    pygame.quit()

def buy_x2():
    global klical, x2
    if x2:
        x2click.hide()
        x2click.setText("х2 Клики (Купленно)")
        x2click2.show()
    elif klical >= 50:
        x2click.hide()
        x2click2.show()
        klical -=50
        x2 = True
        save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)
        x2click.setText("х2 Клики (Купленно)")
        schet.setText(f'Накликал: {klical}')
    else:
        x2click.setText("Недостаточно кликов")
    

def buy_x2_2():
    global klical, x2_2
    if x2_2:
        x2click2.setText("х4 Клики (Купленно)")
    elif klical >= 200:
        klical -= 200
        x2_2 = True
        save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)
        x2click2.setText("х4 Клики (Купленно)")
        schet.setText(f'Накликал: {klical}')
    else:
        x2click2.setText("Недостаточно кликов")

def buy_auto():
    global klical, autoclicker_nox2
    if autoclicker_nox2:
        autoclick.hide()
        autoclickx2.show()
        autoclick.setText("АвтоКликер (Куплено)")
    elif klical >= 400:
        autoclick.hide()
        autoclickx2.show()
        klical -= 400
        autoclicker_nox2 = True
        save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)
        autoclick.setText("АвтоКликер (Куплено)")
        schet.setText(f'Накликал: {klical}')
    else:
        autoclick.setText("Недостаточно кликов")

def buy_autox2():
    global klical, autoclicker_x2
    if autoclicker_x2:
        autoclickx2.setText("АвтоКликер x2 (Куплено)")
    elif klical >= 800:
        klical -= 800
        autoclicker_x2 = True
        save_data(klical, x2, autoclicker_nox2, autoclicker_x2, x2_2)
        autoclickx2.setText("АвтоКликер x2 (Куплено)")
        schet.setText(f'Накликал: {klical}')
    else:
        autoclickx2.setText("Недостаточно кликов")

def obdate():
    schet.setText(f'Накликал: {klical}')

def shopping():
    line1.addWidget(schet)
    line1.addWidget(ochki_obn)
    line1.addWidget(x2click)
    line2.addWidget(autoclick)
    line2.addWidget(autoclickx2)
    line1.addWidget(x2click2)

    x2click2.clicked.connect(buy_x2_2)
    autoclickx2.clicked.connect(buy_autox2)
    autoclick.clicked.connect(buy_auto)
    x2click.clicked.connect(buy_x2)
    ochki_obn.clicked.connect(obdate)

    win_shop.setLayout(main2_line)
    win_shop.show()

shop.clicked.connect(shopping)
play.clicked.connect(lambda: threading.Thread(target=playing, daemon=True).start())

window.setLayout(main_line)
window.show()
app.exec()