import pygame

class SoundMgr:
    def __init__(self, sw_game):
        self.settings =  sw_game.settings
        self.mr_sound = self.settings.sound_resourse
        self.bg_sound = self.settings.sound_bg_resourse

    def start_sound(self):
        pygame.mixer.Sound.play(self.mr_sound, 0)

    def start_bg_music(self):
        pygame.mixer.Sound.play(self.bg_sound, -1)

