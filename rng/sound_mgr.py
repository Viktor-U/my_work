import pygame

class SoundMgr:
    def __init__(self, rn_game):
        self.settings =  rn_game.settings
        self.bg_sound = self.settings.sound_bg_resourse
        self.lol_sound = self.settings.lol_sound_resourse
        self.change_volume(2)
        self.start_bg_music()

    def start_bg_music(self):
        pygame.mixer.Sound.play(self.bg_sound, -1)
    
    def start_lol_sound(self):
        pygame.mixer.Sound.play(self.lol_sound, 0)

    def change_volume(self, volume):
        real_volume = 0

        match volume:
            case 0:
                real_volume = 0
            case 1:
                real_volume = 0.05
            case 2:
                real_volume = 0.2
            case 3:
                real_volume = 1.00


        pygame.mixer.Sound.set_volume(self.bg_sound, real_volume)

