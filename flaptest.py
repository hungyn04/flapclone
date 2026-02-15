import time, os
import pygame as pg

os.chdir(os.path.realpath(os.path.dirname(__file__)))
pg.init()

scrw, scrh = 360, 480
screen = pg.display.set_mode((scrw, scrh), pg.RESIZABLE)
pg.display.set_caption("Flappy Clone")
keypress = False
fullscreen = False
# clock = pg.time.Clock()
lastt = 0
execevent = pg.USEREVENT + 1
pg.time.set_timer(execevent, 1000)
scalefactor = 2


def loadassets(resdir):
    leres = []
    for i in resdir:
        leres.append(pg.image.load(i))
    return leres


def updatescreen():
    pg.display.update()
    screen.fill((0, 0, 0))


assets = (
    ("./textures/bg1.png", "./textures/bg2.png"),
    ("./textures/bird1.png", "./textures/bg2.png"),
)
bgcolor = {"bg1": ((78, 192, 202), (94, 226, 112)), "bg2": ((0, 135, 147), (0, 163, 0))}
bg = loadassets(["./textures/bg1.png", "./textures/bg2.png"])[0]
bg = pg.transform.scale_by(bg, scalefactor)

_gamerun = True
while _gamerun:
    # clock.tick(60)
    t = time.time()
    if not t - lastt == 0:
        deltaTime = (t - lastt) * 30
    lastt = t
    screeninf = pg.display.Info()
    width, height = screeninf.current_w, screeninf.current_h
    key = pg.key.get_pressed()
    if not fullscreen:
        scrw, scrh = width, height
    if key[pg.K_F11]:
        if not keypress:
            keypress = True
            if fullscreen:
                pg.display.set_mode((scrw, scrh), pg.RESIZABLE)
                fullscreen = False
            else:
                pg.display.set_mode((0, 0), pg.FULLSCREEN)
                fullscreen = True
    else:
        keypress = False
    for event in pg.event.get():
        if event.type == pg.QUIT:
            _gamerun = False
        if event.type == execevent:
            # print(round(30 / deltaTime))
            print(
                "FPS:",
                round(30 / deltaTime),
                "\nScreen res:",
                width,
                "x",
                height,
                "\nDebug: ",
                width // 414 + 1,
                "\n-------------------",
            )
    pg.draw.rect(screen, bgcolor["bg1"][0], pg.Rect(0, 0, width, height / 2))
    pg.draw.rect(screen, bgcolor["bg1"][1], pg.Rect(0, height / 2, width, height / 2))
    for i in range(width // 414 + 1):
        screen.blit(bg, ((bg.get_width() - 66) * i, height / 2 - bg.get_height() / 2))
    updatescreen()
pg.quit()
