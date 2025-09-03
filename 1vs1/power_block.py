import pygame
import random
from pygame.sprite import Sprite


class PowerBlock(Sprite):
    def __init__(self, sw_game):
        super().__init__()
        self.screen = sw_game.screen
        self.settings = sw_game.settings
        self.secreen_rect = sw_game.screen.get_rect()
        self.direction = random.choice(list({-1,1})) # -1 left, 1 right

        self.image = self.settings.random_box_resourse
        self.rect = self.image.get_rect()     
        self.rect.center = self.screen.get_rect().center
        self.x = float(self.rect.x)

    def update(self):
        
        if(self.x <= 100):
            self.direction = 1  #go to right
        elif(self.x > 1100 - self.rect.width):
            self.direction = -1 #go to left

        self.x += self.settings.block_speed * self.direction
        self.rect.x = self.x

    def blitme(self):
        self.screen.blit(self.image, self.rect)