import pygame
import configparser

class Settings:

    def __init__(self):

        # Create a ConfigParser object
        config = configparser.ConfigParser()

        # Read the configuration file
        config.read('config.ini')


        #game display
        self.screen_width = config.getint('Game display', 'screen_width')
        self.screen_height = config.getint('Game display', 'screen_height')
        self.bg_resourse = pygame.image.load(config.get('Game display', 'bg_resourse'))#1200/800
        self.top_bg_resourse = pygame.image.load(config.get('Game display', 'top_bg_resourse'))
        self.bottom_bg_resourse = pygame.image.load(config.get('Game display', 'bottom_bg_resourse'))

        #border
        self.border_color = (config.getint('Border', 'border_color_R'),
                             config.getint('Border', 'border_color_G'),
                             config.getint('Border', 'border_color_B'))
        self.horizontal_border_width = config.getint('Border', 'horizontal_border_width')
        self.horizontal_border_height = config.getint('Border', 'horizontal_border_height')
        self.verticale_border_width = config.getint('Border', 'verticale_border_width')
        self.verticale_border_height = config.getint('Border', 'verticale_border_height')
        self.border_background_resourse = pygame.image.load( config.get('Border', 'border_background_resourse'))#1200/800

        #symbols
        self.img_1 = pygame.image.load(config.get('Symbols', 'img_1'))#200/200
        self.img_2 = pygame.image.load(config.get('Symbols', 'img_2'))#200/200
        self.img_3 = pygame.image.load(config.get('Symbols', 'img_3'))#200/200
        self.img_4 = pygame.image.load(config.get('Symbols', 'img_4'))#200/200
        self.img_5 = pygame.image.load(config.get('Symbols', 'img_5'))#200/200

        #timer rate
        self.stop_first_reel_rate = config.getint('Timer rate', 'stop_first_reel_rate')
        self.stop_second_reel_rate = config.getint('Timer rate', 'stop_second_reel_rate')
        self.stop_third_reel_rate = config.getint('Timer rate', 'stop_third_reel_rate')
        self.stop_fourth_reel_rate = config.getint('Timer rate', 'stop_fourth_reel_rate')
        self.stop_fifth_reel_rate = config.getint('Timer rate', 'stop_fifth_reel_rate')
        self.check_for_win_rate = config.getint('Timer rate', 'check_for_win_rate')
    
        #reel combinations
        # self.fake_first_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.fake_second_reel_combination = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.fake_third_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.fake_forth_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.fake_fifth_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.first_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.second_reel_combination = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.third_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.forth_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        # self.fifth_reel_combination  = list([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
        self.first_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.second_reel_combination = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.third_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.forth_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fifth_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fake_first_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fake_second_reel_combination = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fake_third_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fake_forth_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        self.fake_fifth_reel_combination  = list([0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,4,1,1,1,1,1,1,3,0,0,0,0,2,2,2,2,4,1,1,1,1,1,3,4,4,4,1,1,1,1])
        #free
        self.free_first_reel_combination  = list([0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,4,4,4,4,4])
        self.free_second_reel_combination = list([0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,4,4,4,4,4])
        self.free_third_reel_combination  = list([0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,4,4,4,4,4])
        self.free_forth_reel_combination  = list([0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,4,4,4,4,4])
        self.free_fifth_reel_combination  = list([0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,4,4,4,4,4])
        self.free_fake_first_reel_combination  = list([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3])
        self.free_fake_second_reel_combination = list([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3])
        self.free_fake_third_reel_combination  = list([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3])
        self.free_fake_forth_reel_combination  = list([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3])
        self.free_fake_fifth_reel_combination  = list([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3])

        #button 
        self.settings_resourse = pygame.image.load('img/settings.png')

        #win_anim
        self.win_anim_resourse = pygame.image.load('img/win_symb.png')

        #soudns
        self.sound_bg_resourse = pygame.mixer.Sound('mp3/bg_sound.mp3')
        self.lol_sound_resourse = pygame.mixer.Sound('mp3/lol.mp3')

        #currency
        self.currency = 'EUR'