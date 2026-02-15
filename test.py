"""import matplotlib.pyplot as plt
import numpy as np

# Nhập hàm số
equation = input("Nhập hàm số: ")

# Tạo mảng giá trị x
x = np.linspace(-500, 1000, 1000)

# Tính giá trị y tương ứng với từng giá trị x
y = eval(equation)

# Vẽ đồ thị
plt.plot(x, y)
plt.xlabel("Giá trị x")
plt.ylabel("Giá trị y")
plt.title("Đồ thị hàm số {}".format(equation))
plt.show()"""

"""list = [0]
list2 = [0, 1] * 0
list3 = [0, 1] + [1, 2]
list[1]
"""


"""def set_state(self, act: str, state: bool):
    __a = self.trigger_state[self.trigger_act.index(act)]
    __a = state
    return __a"""

"""import pygame

print(str((pygame.K_F11, pygame.K_SPACE)))"""

"""import pygame

pygame.init()
window = pygame.display.set_mode((500, 150))
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 100)
# text = font.render('Hello World', False, (255, 0, 0))
text = font.render("Hello World", True, (255, 0, 0))

background = pygame.Surface(window.get_size())
ts, w, h, c1, c2 = 50, *window.get_size(), (128, 128, 128), (64, 64, 64)
tiles = [((x * ts, y * ts, ts, ts), c1 if (x + y) % 2 == 0 else c2) for x in range((w + ts - 1) // ts) for y in range((h + ts - 1) // ts)]
for rect, color in tiles:
    pygame.draw.rect(background, color, rect)

run = True
while run:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    window.blit(background, (0, 0))
    window.blit(text, text.get_rect(center=window.get_rect().center))
    pygame.display.flip()

pygame.quit()
exit()"""
"""ltime_queue = []
queue_index = 1

ltime_queue += [0] * (queue_index + 1 - len(ltime_queue))

print(ltime_queue)"""

"""import time
import curses


def pbar(window):
    for i in range(10):
        window.addstr(10, 10, "[" + ("=" * i) + ">" + (" " * (10 - i)) + "]")
        window.refresh()
        time.sleep(0.5)


curses.wrapper(pbar)"""
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))

# sur = pygame.Surface((1024) * 2, pygame.SRCALPHA).convert_alpha()
sur = pygame.image.load("textures/atlas.png").convert_alpha()
test = pygame.surface.Surface(sur.get_rect().size, pygame.SRCALPHA)
test.blit(sur, (0, 0), (48, 488, 56, 98))
rect = sur.get_rect()
quit = False
a = 676
# a.append(("sdfsf", "sdfsdf", "fsdFS"))
print([a] * 2)
while not quit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit = True
    screen.fill("white")
    screen.blit(test, test.get_rect())
    pygame.display.update()

PROPERTIES = {"flap_height": 10.2, "gravity_down_force": 1.15, "gravity_air_resistance": -16}

print(PROPERTIES["flap_height"])
