import pygame, os
import time


class fullscreen_control(object):
    def __init__(self):
        self.last_ww = self.last_wh = 0

    def set(self, state: bool, res: tuple):
        if state:
            self.last_ww, self.last_wh = res
            pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            return
        if pygame.display.is_fullscreen():
            pygame.display.set_mode((0, 0))
            pygame.display.set_mode((self.last_ww, self.last_wh), pygame.RESIZABLE)


class import_resource(object):

    def image(self, name: str, transparent: bool = True):
        __loaded_img = pygame.image.load(os.path.join("textures", name))
        return __loaded_img.convert_alpha() if transparent else __loaded_img.convert()

    def images(self, names: tuple, transparent: bool = True):
        __img_result = []
        for __img_elm in names:
            __img_result.append(self.image(__img_elm, transparent))
        return __img_result

    def sound(self, name: str):
        return pygame.mixer.Sound(os.path.join("sounds", name))

    def sounds(self, names: tuple):
        __snd_result = []
        for __snd_elm in names:
            __snd_result.append(self.sound(__snd_elm))
        return __snd_result


ATLAS_SIZE = 1024


class spritesheet(object):
    def __init__(self):
        self.sprite_name = []
        self.sprite_info = []
        self.spritesheet = pygame.Surface((ATLAS_SIZE, ATLAS_SIZE), pygame.SRCALPHA).convert_alpha()

    def load(self, atlas_img: str, atlas_ins: str):
        self.spritesheet.blit(imp_res.image(atlas_img), (0, 0))
        with open(os.path.join("textures", atlas_ins), "r") as __atlas_data:
            for __sprite in __atlas_data.readlines():
                __spr_name = __sprite.strip("\n").split(" ", 1)
                __spr_pldata = __spr_name[1].split(" ")
                self.sprite_name.append(__spr_name[0])
                self.sprite_info.append(pygame.Rect(round(float(__spr_pldata[2]) * ATLAS_SIZE), round(float(__spr_pldata[3]) * ATLAS_SIZE), int(__spr_pldata[0]), int(__spr_pldata[1])))

    def get_tex_index(self, name: str):
        return self.sprite_name.index(name)

    def get_tex_indexes(self, names: tuple):
        return [self.get_tex_index(__name) for __name in names]

    def get_texture(self, tex_index: int):
        return self.spritesheet.subsurface(self.sprite_info[tex_index])

    def get_texture_alt(self, tex_index: int, des: pygame.Surface, custom_pos: tuple = None):
        des.blit(self.spritesheet, (0, 0) if custom_pos == None else custom_pos, self.sprite_info[tex_index])

    def get_textures(self, tex_indexes: tuple):
        return [self.get_texture(__tindex) for __tindex in tex_indexes]


class timing_control(object):
    def __init__(self):
        self.dt_time = self.gdt_time = 1
        self.prog_time = self.game_time = self.last_time = 0
        self.ltime_queue = []
        self.tr_queue = []
        self.clock = pygame.time.Clock()
        self.fps = 0
        self.oscillate = lambda speed, amplitude: round(amplitude * 2 * abs(self.game_time * speed - int(self.game_time * speed + 0.5)))

    def calc_fps(self):
        self.fps = round(30 / (self.dt_time / gamevar.timing_speed))

    def trigger(self, queue_index: int, duration: float, wait: bool = False, immediate: bool = False):
        __tick = time.perf_counter()
        __ltq_len = len(self.ltime_queue)
        if __ltq_len <= queue_index:
            self.ltime_queue += [None] * (queue_index + 1 - __ltq_len)
            return immediate or duration == 0
        if duration == 0:
            return False
        if self.ltime_queue[queue_index] == None:
            self.ltime_queue[queue_index] = __tick
        if __tick - self.ltime_queue[queue_index] > duration:
            self.ltime_queue[queue_index] = None if wait else __tick
            return True
        return False

    def tick(self):
        self.last_time = time.perf_counter()
        self.clock.tick(gamevar.capped_fps)

    def update(self):
        self.game_time += self.gdt_time / 1720
        self.prog_time += self.dt_time / 1720
        self.dt_time = (time.perf_counter() - self.last_time) * 30 * gamevar.timing_speed
        self.gdt_time = self.dt_time * (not state.game_paused)


class render_control(object):
    def __init__(self):
        pygame.font.init()
        self.font = pygame.font.SysFont("Lucida Console", 12)
        self.bg = pygame.surface.Surface((1, 1), pygame.SRCALPHA).convert_alpha()
        self.bg.fill((0, 0, 0, 128))

    def text(self, content: str, des: pygame.Surface, align: tuple = (0, 0), offset: tuple = (0, 0), area: tuple = None, with_bg: bool = False, color="white", antialiasing: bool = True):
        # align: (horizontal, vertical) ---- 0: left/top, 1: middle, 2: right/bottom
        __line_list = content.split("\n")
        __line_count = len(__line_list)
        for __lindex, __lcurrent in enumerate(__line_list):
            __text = self.font.render(__lcurrent, antialiasing, color)
            __text_rect = __text.get_rect(topleft=(0, 0))
            __w, __h = area if isinstance(area, tuple) else (gamevar.window_w, gamevar.window_h)
            __al_offset_x = (0, __w / 2 - __text_rect.width / 2, __w - __text_rect.width)
            __al_offset_y = (__text_rect.height * __lindex, __h / 2 - (__line_count * __text_rect.height) / 2 + __text_rect.height * __lindex, __h - __line_count * __text_rect.height + __text_rect.height * __lindex)
            __text_rect.x = __al_offset_x[align[0]] + offset[0]
            __text_rect.y = __al_offset_y[align[1]] + offset[1]
            if with_bg:
                des.blit(pygame.transform.scale(self.bg, __text_rect.size), __text_rect.topleft, (0, 0, __text_rect.width, __text_rect.height))
            des.blit(__text, __text_rect)


class modified_coordinate(object):
    def __init__(self):
        self.cvx: float = 0
        self.cvy: float = 0

    def x(self, xp: float):
        return xp + self.cvx

    def y(self, yp: float):
        return -yp + self.cvy

    def xy(self, xp: float, yp: float):
        return (self.x(xp), self.y(yp))


GAMEMAIN = 0
GAMEREADY = 1
GAMESTART = 2
GAMEOVER = 3


class game_state(object):
    def __init__(self):
        self.game_paused = False
        self.game_phase = GAMEMAIN
        self.game_exit = False


class game_variable(object):
    def __init__(self):
        self.capped_fps = 0
        self.speed = 1
        self.timing_speed = 1
        self.window_h, self.window_w = 360, 480
        self.score = 0
        self.high_score = 0
        self.bg_variant = 0
        self.bird_variant = 0


class game_setting(object):
    def load(self, path: str):
        pass

    def save(self, path: str):
        pass


fullscreen = fullscreen_control()
imp_res = import_resource()
ssheet = spritesheet()
timing = timing_control()
render = render_control()
mcord = modified_coordinate()
state = game_state()
gamevar = game_variable()
setting = game_setting()
