from modules.core import *
import pygame

TEXLIST_PIPE = "pipe_down", "pipe_up"
TEXLIST_GRND = "land"

pipe_index = ssheet.get_tex_indexes(TEXLIST_PIPE)


class pipe_class(pygame.sprite.Sprite):
    def __init__(self, up: bool, y: float, beginx: float):
        super().__init__()
        self.image = pygame.surface.Surface(ssheet.sprite_info[pipe_index[0]].size, pygame.SRCALPHA).convert_alpha()
        self.direction = up
        self.pipe_gap = 96
        if self.direction:
            ssheet.get_texture_alt(pipe_index[1], self.image)
            self.rect = self.image.get_rect(midtop=(0, 0))
            self.ypos = y - self.pipe_gap / 2
        else:
            ssheet.get_texture_alt(pipe_index[0], self.image)
            self.rect = self.image.get_rect(midbottom=(0, 0))
            self.ypos = y + self.pipe_gap / 2
        self.xpos: float = beginx

    def movement(self):
        if state.game_phase in (GAMESTART, GAMEOVER):
            self.xpos -= gamevar.speed * 3.8 * timing.gdt_time * (state.game_phase != GAMEOVER)
            return

    def update(self):
        self.rect.x = mcord.x(self.xpos)  # + shake_x
        self.rect.y = 0  # shake_y
        self.movement()
        if self.direction:
            self.rect.top = mcord.y(self.ypos)
        else:
            self.rect.bottom = mcord.y(self.ypos)
        if self.rect.right < 0:
            self.kill()


def generate_pipe(ypos: int, beginx: int):
    pipe.add(pipe_class(True, ypos, beginx))
    pipe.add(pipe_class(False, ypos, beginx))


class ground_class(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # self.ground = ssheet.image(TEXLIST_GRND)


pipe = pygame.sprite.Group()
ground = pygame.sprite.Group()
