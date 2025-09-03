from pygame.sprite import Sprite

class Laser(Sprite):
    def __init__(self, sw_game, player):
        super().__init__()
        self.screen = sw_game.screen
        self.settings = sw_game.settings
        self.color = player.color
        self.player = player

        
        if (self.color == "red"):
            self.image = self.settings.red_laser_resourse
            self.direction = -1 # direction up
            self.rect = self.image.get_rect()
            self.rect.midtop = player.rect.midtop
        else: # (self.coler == "blue"):
            self.image = self.settings.blue_laser_resourse
            self.direction = 1 # direction down
            self.rect = self.image.get_rect()
            self.rect.midbottom = player.rect.midbottom


        
        self.y = float(self.rect.y)
    
    def update(self):
        self.y += self.settings.laser_speed * self.direction
        self.rect.y = self.y
    
    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def get_power_bigger_laser(self):
        if (self.color == "red"):
            self.image = self.settings.red_big_laser_resourse
            self.rect = self.image.get_rect()            
            self.rect.midbottom = self.player.rect.center
            
        else: # (self.coler == "blue"):
            self.image = self.settings.blue_big_laser_resourse
            self.rect = self.image.get_rect()
            self.rect.midtop = self.player.rect.center

        self.y = float(self.rect.y)