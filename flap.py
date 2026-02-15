from os import chdir, path, environ, system, name

chdir(path.realpath(path.dirname(__file__)))
environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"

from modules import debug
import pygame, random

pygame.init()
screen = pygame.display.set_mode(debug.custom_res, flags=pygame.RESIZABLE | (pygame.SCALED * debug.vsync), vsync=debug.vsync)
pygame.display.set_icon(pygame.image.load(path.join("textures", "icon.png")).convert_alpha())
pygame.display.set_caption("Flappy Clone")

from modules.core import *

ssheet.load("atlas.png", "atlas.txt")

from modules import bird, obstacle, scene, event

# shake_x = shake_y = 0


"""def shake():
    shake_x = randint(-3, 3)
    shake_y = randint(-2, 2)
    if shake_x + shake_y == 0:
        while shake_x == 0:
            shake_x = randint(-3, 3)
    shake_x = shake_y = 0"""


# obstacle.generate_pipe(150, gamevar.window_h / 2)

"""rand_background = 0
scene_background = imp_res.images(("./textures/bg1.png", "./textures/bg2.png"))
scene_bg_width, scene_bg_height = (
    scene_background[0].get_width(),
    scene_background[0].get_height(),
)"""

# scene_ground = imp_res.images(["./textures/ground.png"])
# scene_ground_rect = scene_ground.get_rect(midtop=(0, 0))
# scene_ground_x = 0

fullscreen.set(debug.reg_fscr, debug.custom_res)
gamevar.timing_speed = debug.custom_spd
gamevar.capped_fps = debug.custom_capped_fps
system("cls" if name == "nt" else "clear") if debug.debug else None

val = 0
val2 = 0

while not state.game_exit:
    timing.tick()
    gamevar.window_w, gamevar.window_h = screen.get_size()
    mcord.cvx, mcord.cvy = int(gamevar.window_w / 2), int(gamevar.window_h / 2)
    event.action.handle()
    event.process_event()
    try:
        if (mcord.cvx - obstacle.pipe.sprites()[-1].xpos) >= 157 and state.game_phase == GAMESTART:
            obstacle.generate_pipe(random.randint(-200, 200), obstacle.pipe.sprites()[-1].xpos + 157)
    except IndexError:
        obstacle.generate_pipe(random.randint(-200, 200), mcord.cvx)
    """if space_pressed:
        state.game_phase = GAMESTART"""
    """for i in range(0, 2):
        pygame.draw.rect(
            screen,
            scene_background[rand_background].get_at((0, (scene_bg_height - 1) * i)),
            pygame.Rect(0, mcord.cvy * i, gamevar.window_w, mcord.cvy),
        )
    for i in range(mcord.cvx // 207 + 1):
        for j in range(-1, 2, 2):
            screen.blit(
                scene_background[rand_background],
                (
                    mcord.cvx - scene_bg_width / 2 + i * j * 276,
                    mcord.cvy - scene_bg_height / 2,
                ),
            )"""
    bird.bird.update()
    obstacle.pipe.update()
    scene.draw_bg(gamevar.bg_variant, screen)
    obstacle.pipe.draw(screen)
    bird.bird.draw(screen)
    """scene_ground_rect = pygame.Rect(
        0, scene_ground_rect.y, window_w, scene_ground_rect.height
    )
    if scene_ground_x < -13 + render.gdt_time:
        scene_ground_x = 11
    scene_ground_x += setting.speed * render.gdt_time * state.game_phase != GAMEOVER
    scene_ground_y = (24 - mcord.cvy) * (mcord.cvy < 220) - 196 * (mcord.cvy > 219)
    scene_ground_rect.y = mcord.y(scene_ground_y)
    for i in range(window_w // 480 + 2):
        for j in range(-1, 2, 2):
            # scene_ground_rect.centerx = scene_ground_x + mcord.cvx + i * j * 480
            screen.blit(
                scene_ground,
                (scene_ground_x + mcord.cvx + i * j * 480, scene_ground_rect.y),
            )"""
    # scene.draw_extended_ground(screen)
    """if render.trigger_interval(1, 0.25):
        # value = ["test", "test2"]
        value = f"FPS: {round(render.clock.get_fps())}\nResolution: {gamevar.window_w}x{gamevar.window_h}\n"
    value_rt = f"Velocity: {bird.bird.sprites()[0].gravity}"
    for index, line in enumerate((value + value_rt).split("\n")):
        val = text.render(line, True, "white")
        shift = val.get_rect(topleft=(0, val.get_height() * index))
        bg = pygame.Surface(shift.size, pygame.SRCALPHA)
        bg.fill(pygame.color.Color(0, 0, 0, 128))
        screen.blit(bg, shift)
        screen.blit(val, shift)
    val = text.render("v0.0.1", True, "white")
    shift = val.get_rect(bottomright=(gamevar.window_w, gamevar.window_h))
    bg = pygame.Surface(shift.size, pygame.SRCALPHA)
    bg.fill(pygame.color.Color(0, 0, 0, 128))
    screen.blit(bg, shift)
    screen.blit(val, shift)"""
    """for spr in obstacle.pipe.sprites():"""
    # __bg = pygame.Surface((500, 500), pygame.SRCALPHA)
    # __bg.fill(pygame.color.Color(0, 0, 0, 128))
    # screen.blit(__bg, bird.bird.rect, bird.bird.rect)
    if timing.trigger(1, 0.25):
        timing.calc_fps()
    # render.text("Fuck you!", screen, (2, 2), (0, 0), bird.bird.bounding_box.topleft, True)
    # screen.blit(ssheet.get_texture(69), mcord.xy(-ssheet.sprite_info[69].width / 2, ssheet.sprite_info[69].height / 2 - 13))
    # render.text(f"{gamevar.window_w} x {gamevar.window_h}", screen, (2, 0), with_bg=True)
    # render.text(f"FPS: {timing.fps}", screen, (0, 2), with_bg=True)
    ## render.text(f"Hoang hon keo den noi chan troi\nLam ta nho mai mot thoi da qua\nNoi xa nguoi da di roi\nBoi hoi xao xuyen khong sao nguoi long", screen, with_bg=True)
    ## render.text(str(a(render.prog_time * 50)), screen, offset=(0, 15), with_bg=True)
    ## render.text("Project by HungNguyen\nsomething else", screen, (0, 2), with_bg=True)
    # render.text("v0.0.5", screen, (2, 2), with_bg=True)
    # if debug.debug and timing.trigger(0, 0.25, True):
    #    debug.display(timing.fps, gamevar.window_w, gamevar.window_h, 0)
    if timing.trigger(0, 0.25, True, immediate=False):
        timing.calc_fps()
        val += 1 / timing.fps
        val2 += 1
        # debug.display(timing.fps, gamevar.window_w, gamevar.window_h, 0)
    if val2:
        render.text(f"FPS: {1/(val/val2)}", screen, (0, 2), with_bg=True)
    pygame.display.update()
    timing.update()

print("\033[?25h", end="")
