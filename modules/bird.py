from modules.core import *
import pygame, math
from random import randint
from modules import obstacle, debug

TEXLIST = "bird0_0", "bird0_1", "bird0_2", "bird1_0", "bird1_1", "bird1_2", "bird2_0", "bird2_1", "bird2_2"
TEXINDEX = ssheet.get_tex_indexes(TEXLIST)
PROPERTIES = {"flap_height": 10.2, "gravity_down_force": 1.15, "gravity_air_resistance": -16}


class bird_new(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.bird_state = ssheet.get_texture(TEXINDEX[self.bird_variant + self.wing_progress])

    def randomize_variant(self):
        self.bird_variant = randint(0, 2) * 3

    def idle_animation(self, x: int = mcord.x(0), y: int = mcord.y(0)):
        self.wing_progress = 0

    def flap(self):
        pass

    def check_collision(self):
        pass

    def update(self, screen):
        self.image = pygame.transform.rotozoom(ssheet.get_texture(self.tex_index[self.bird_variant + self.wing_progress]), 360 + 90 - self.rotate_angle, 1)


class bird_class(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.gravity = self.xpos = self.ypos = 0
        self.tex_index = ssheet.get_tex_indexes(TEXLIST)
        # _rand = randint(0, 2) * 3
        # self.image_dup = ssheet.get_texture
        # self.rect = self.image_dup.get_rect(center=(0, 0))
        self.sound = imp_res.sounds(("wing.wav", "hit.wav", "falling.wav"))
        self.rotate_angle = 90
        self.fly = self.still_coll = self.play_falling_sound = False
        self.wing_progress = 0

    def prcss_input(self):
        if self.fly and self.rect.y >= -10 and state.game_phase == GAMESTART and not state.game_paused:
            self.gravity = 10.2 + timing.gdt_time / 2
            self.sound[0].play()
        self.fly = False

    def prcss_gravity(self):
        if state.game_phase in (GAMESTART, GAMEOVER):
            self.gravity -= 1.15 * timing.gdt_time
            self.gravity = max(-16, self.gravity)
            self.ypos += self.gravity * timing.gdt_time
            """if self.ypos < mcord.y(flap.scene_ground_rect.top) + 11:
                self.ypos = mcord.y(flap.scene_ground_rect.top) + 11"""
            self.ypos = max(self.ypos, -mcord.cvy + 82)

    def pos_anm_ctrl(self):
        # self.image = pygame.surface.Surface(ssheet.sprite_info[self.tex_index[0]].size)
        # ssheet.get_texture_alt(self.tex_index[self.bird_variant + self.wing_progress], self.image)
        self.image = pygame.transform.rotozoom(ssheet.get_texture(self.tex_index[gamevar.bird_variant * 3 + self.wing_progress]), 360 + 90 - self.rotate_angle, 1).convert_alpha()
        # rotozoom somehow make the image blurry only at 0 degs, so plus 360 degs to supress this behaviour
        self.rect = self.image.get_rect()
        __x, __y = mcord.x(self.xpos), mcord.y(self.ypos)
        self.bounding_box = pygame.rect.Rect(round(__x) - 8, round(__y) - 12, 20, 24)
        self.rect.x = round(__x - self.image.get_width() / 2)  # + shake_x
        self.rect.y = round(__y - self.image.get_height() / 2)  # + shake_y
        self.xpos = -(mcord.cvx / 2.6)
        if state.game_phase in (GAMEMAIN, GAMEREADY):
            self.ypos = math.sin(timing.game_time * 480) * 4
            self.rotate_angle = 90
            self.gravity = 0
            self.wing_progress = timing.oscillate(124, 2)
            return
        if self.gravity > 0 or self.rotate_angle <= 90:
            self.wing_progress = timing.oscillate(248, 2)
        else:
            self.wing_progress = 1
        if self.gravity > 0:
            self.rotate_angle -= 16 * timing.gdt_time
            self.rotate_angle = max(70, self.rotate_angle)
            return
        self.rotate_angle += abs(self.gravity) ** 2 * 2 / 30 * timing.gdt_time
        self.rotate_angle = min(180, self.rotate_angle)

    def collision(self):
        for spr in obstacle.pipe.sprites():
            coll_pipe = self.bounding_box.colliderect(spr.rect)
            if coll_pipe:
                break
        coll_ground = 0  # self.rect.colliderect(scene_ground_rect)
        return (coll_ground, coll_pipe)

    def hit(self):
        if True in self.collision() and state.game_phase == GAMESTART:
            if not self.still_coll:
                state.game_phase = GAMEOVER
                self.sound[1].play()
                if self.collision()[1] == True:
                    self.play_falling_sound = True
                # shake()
                self.still_coll = True
        else:
            self.still_coll = False
        self.fall_sound()

    def fall_sound(self):
        if self.play_falling_sound:
            if timing.trigger(2, 0.3, True):
                self.sound[2].play()
                self.play_falling_sound = False

    def update(self):
        self.pos_anm_ctrl()
        self.prcss_input()
        self.prcss_gravity()
        if not debug.undying:
            self.hit()

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect)


"""class bird_wing_class(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.wing_state = imp_res.images(("./textures/wing1.png", "./textures/wing2.png", "./textures/wing3.png"))
        self.image = self.image_dup = self.wing_state[1]
        self.rect = self.image.get_rect(center=(0, 0))
        self.wing_progress = 0

    def anm(self):
        self.wing_progress = ((bird.sprites()[0].gravity != 0) * 1100 + 800) * (bird.sprites()[0].rotate_angle < 120) * timing.game_time
        self.image_dup = self.wing_state[round(asin(sin(self.wing_progress)) / 1.05) + 1]
        self.image = pygame.transform.rotate(self.image_dup, 90 - bird.sprites()[0].rotate_angle)

    def update(self):
        self.anm()
        self.rect.x = bird.sprites()[0].rect.x
        self.rect.y = bird.sprites()[0].rect.y"""


bird = bird_class()
# bird.add([bird_class()])
