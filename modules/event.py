from modules.core import *
import pygame
from modules import bird, obstacle, debug
from random import randint


class action_list(object):
    def __init__(self):
        self.trigger_act = ("quit", "fullscreen", "flap", "debug", "randomize_bg", "pause")
        self.trigger_state = [False] * len(self.trigger_act)
        self.trigger_key = (None, pygame.K_F11, (pygame.K_SPACE, pygame.K_UP), pygame.K_d, pygame.K_r, pygame.K_ESCAPE)

    def state(self, act: str, state: bool = None):
        if state == None:
            return self.trigger_state[self.trigger_act.index(act)]
        else:
            self.trigger_state[self.trigger_act.index(act)] = state

    def handle(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.state("quit", True)
            elif event.type == pygame.KEYDOWN:
                for act_index, act_elm in enumerate(self.trigger_act):
                    self.state(act_elm, str(event.key) in str(self.trigger_key[act_index]))
            elif event.type == pygame.FINGERDOWN:
                self.state("flap", True)
            elif event.type == pygame.VIDEORESIZE:
                pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE | pygame.DOUBLEBUF)


action = action_list()


def process_event():
    for act_index, act_state in enumerate(action.trigger_act):
        if action.state(act_state):
            if act_state == "quit":
                state.game_exit = True
            elif act_state == "fullscreen":
                fullscreen.set(not pygame.display.is_fullscreen(), (gamevar.window_w, gamevar.window_h))
            elif act_state == "flap":
                if state.game_phase == GAMEMAIN:
                    state.game_phase = GAMEREADY
                if state.game_phase == GAMEREADY:
                    state.game_phase = GAMESTART
                if state.game_phase == GAMESTART:
                    bird.bird.fly = True
                if state.game_phase == GAMEOVER:
                    state.game_phase = GAMEREADY
                    gamevar.bg_variant = randint(0, 1)
                    gamevar.bird_variant = randint(0, 2)
                    obstacle.pipe.empty()
            elif act_state == "pause":
                state.game_paused = not state.game_paused
        action.trigger_state[act_index] = False
