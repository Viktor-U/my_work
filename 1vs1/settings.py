import pygame

class Settings:

    def __init__(self):
        #game display
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_resourse = pygame.image.load('img/background.jpg')#1200/800
        self.black_screen_resourse = pygame.image.load('img/black_screen.jpeg')#1200/800

        #Players
        self.ship_speed = 1
        self.explosion_resourse = pygame.image.load('img/explosion.png')#120/120
        
        #Laser
        self.laser_speed = 2
        self.laser_limit = 1
        self.red_laser_resourse = pygame.image.load('img/red_laser.png') #15/42
        self.blue_laser_resourse = pygame.image.load('img/blue_laser.png') #15/42
        self.red_big_laser_resourse = pygame.image.load('img/red_laser_big.png') #50/140
        self.blue_big_laser_resourse = pygame.image.load('img/blue_laser_big.png') #50/140

        #Red Player
        self.red_ship_resourse = pygame.image.load('img/red_ship.png')#120/103
        
        #Blue Player
        self.blue_ship_resourse = pygame.image.load('img/blue_ship.png')#120/103
    
        #Special Power
        self.random_box_resourse = pygame.image.load('img/random_power_block.png')
        self.block_speed = 0.5
        self.spawn_power_block_rate = 11000
        self.stoping_first_rate = 2000
        self.stoping_second_rate = 3000
        self.stoping_last_rate = 4000
        self.hide_random_generator_rate = 6000
        self.clear_power_rate = 5000

        #special power icons
        self.first_power_resourse = pygame.image.load('img/first_power.png')
        self.second_power_resourse = pygame.image.load('img/second_power.png')
        self.third_power_resourse = pygame.image.load('img/third_power.png')

        #sound
        self.sound_resourse = pygame.mixer.Sound('mp3/myinstants.mp3')
        self.sound_bg_resourse = pygame.mixer.Sound('mp3/bg_sound.mp3')