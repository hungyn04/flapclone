from modules.core import *
import pygame

TEXLIST = "bg_day", "bg_night"

tex_index = ssheet.get_tex_indexes(TEXLIST)
bg_size = ssheet.sprite_info[tex_index[0]].width / 2, ssheet.sprite_info[tex_index[0]].height / 2


def draw_bg(daynight: bool, screen: pygame.Surface):
    ssheet.get_texture_alt(tex_index[daynight], screen, (mcord.cvx - bg_size[0], mcord.cvy - bg_size[1]))


class visual_effect(object):
    pass
