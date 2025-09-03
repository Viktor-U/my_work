import pygame

class PlayerRed:
    def __init__(self, sw_game):

        self.screen = sw_game.screen
        self.settings = sw_game.settings
        self.screen_rect = sw_game.screen.get_rect()
        self.color  = "red"
        self.ship_speed = self.settings.ship_speed
        self.laser_limit = self.settings.laser_limit


        self.image = self.settings.red_ship_resourse
        self.rect = self.image.get_rect()     

        self.rect.midbottom = self.screen_rect.midbottom

        #Ship horizontal position
        self.x = float(self.rect.x)

        #Movement flags
        self.moving_right = False
        self.moving_left = False

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
           self.x += self.settings.ship_speed
        if self.moving_left and self.x > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x    
    
    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)