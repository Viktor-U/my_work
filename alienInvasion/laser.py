import pygame
import random

from pygame.sprite import Sprite

class Laser(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image = self.settings.laser_resourse

        self.rect = self.image.get_rect()
        aliens_rects = list()
        for alien in ai_game.aliens:
            aliens_rects.append(alien.rect.midtop)

        self.rect.midtop = random.choice(aliens_rects)
        self.y = float(self.rect.y)
    
    def update(self):
        self.y += self.settings.bullet_speed / 2
        self.rect.y = self.y
    
    def blitme(self):
        self.screen.blit(self.image, self.rect)