import pygame

class Settings:

    def __init__(self):
        
        #game settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_resourse = pygame.image.load('img/background.jpg')

        #ship settings
        self.ship_speed = 1.50
        self.ship_resourse = pygame.image.load('img/space_ship.png') #100/100
        self.bullets_allowed = 3
        self.ship_limit = 1

        #bullet settings
        self.bullet_speed = 2
        self.bullet_resourse = pygame.image.load('img/bullet.png') #15/42

        #laser settings
        self.laser_resourse = pygame.image.load('img/laser.png') #15/42

        #alien settings
        self.alien_resourse = pygame.image.load('img/alien_ship.png') #100/43
        self.alien_speed = 1.0
        self.fleet_drop_speed = 0.10
        self.spawn_rate = 4000

        #scoring
        self.alien_points = 1