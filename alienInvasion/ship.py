import pygame

class Ship:
    def __init__(self, ai_game):
        
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        self.image = self.settings.ship_resourse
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