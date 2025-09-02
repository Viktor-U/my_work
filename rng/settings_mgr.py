import pygame
import pygame_menu
import pygame_menu.themes
import random

class SettingsMgr:
    
    def __init__(self, rn_game):
        self.rn_game = rn_game
        self.isActive = False

        self.menu = pygame_menu.Menu('Settings', rn_game.settings.screen_width, rn_game.settings.screen_height,
                       theme=pygame_menu.themes.THEME_DARK)
        
        colores_options = [('Red', (255, 0, 0)),
                            ('Green', (0, 255, 0)),
                            ('Blue', (0, 0, 255)),
                            ('White', (255, 255, 255)),
                            ('Black', (0, 0, 0))]
        
        self.menu.add.selector(
            title='Border color:\t',
            items=colores_options,
            onchange=self.change_background_color)
        
        speed_options = [('Normal', 1000),
                         ('Fast', 500),
                        ('Slow', 1500)]
        
        self.menu.add.selector(
            title='Reel speed:\t',
            items=speed_options,
            onchange=self.change_reel_speed)
        

        sound_options = [('Normal', 2),
                         ('Min', 1),
                        ('Max', 3),
                        ('None', 0)]
        
        self.menu.add.selector(
            title='Music volume:\t',
            items=sound_options,
            onchange=self.change_music_volume)

        currency_options = [('EUR', 'EUR'),
                            ('BGN', 'BGN')]
        
        self.menu.add.selector(
            title='Change currency:\t',
            items=currency_options,
            onchange=self.change_currency)

  
    def change_background_color(self, selected_value, color, **kwargs):
        self.rn_game.settings.border_color = color

    def change_currency(self, selected_currency, currency, **kwargs):
        self.rn_game.settings.currency = currency
        if currency == 'EUR':
            self.rn_game.chep_mgr.cheps =int(self.rn_game.chep_mgr.cheps / 2)
            self.rn_game.chep_mgr.currency_symb = '€'
            self.rn_game.chep_mgr.change_chepche(1)
            self.rn_game.user_interface.chepcheta_user_interface.win_panel.prep_msg('0'+'€')
            self.rn_game.user_interface.chepcheta_user_interface.chep_panel.prep_msg(str(self.rn_game.chep_mgr.cheps) + '€')
            self.rn_game.user_interface.chepcheta_user_interface.first_chep_panel.prep_msg('1€')
            self.rn_game.user_interface.chepcheta_user_interface.second_chep_panel.prep_msg('2€')
            self.rn_game.user_interface.chepcheta_user_interface.third_chep_panel.prep_msg('5€')
            self.rn_game.user_interface.chepcheta_user_interface.fourth_chep_panel.prep_msg('10€')
            self.rn_game.user_interface.chepcheta_user_interface.fifth_chep_panel.prep_msg('50€')
            self.rn_game.user_interface.chepcheta_user_interface.sixth_chep_panel.prep_msg('100€')
        elif currency == 'BGN':
            self.rn_game.chep_mgr.cheps =int(self.rn_game.chep_mgr.cheps * 2)
            self.rn_game.chep_mgr.currency_symb = 'лв'
            self.rn_game.chep_mgr.change_chepche(1)
            self.rn_game.user_interface.chepcheta_user_interface.win_panel.prep_msg('0'+'лв')
            self.rn_game.user_interface.chepcheta_user_interface.chep_panel.prep_msg(str(self.rn_game.chep_mgr.cheps) + 'лв')
            self.rn_game.user_interface.chepcheta_user_interface.first_chep_panel.prep_msg('1лв')
            self.rn_game.user_interface.chepcheta_user_interface.second_chep_panel.prep_msg('2лв')
            self.rn_game.user_interface.chepcheta_user_interface.third_chep_panel.prep_msg('5лв')
            self.rn_game.user_interface.chepcheta_user_interface.fourth_chep_panel.prep_msg('10лв')
            self.rn_game.user_interface.chepcheta_user_interface.fifth_chep_panel.prep_msg('50лв')
            self.rn_game.user_interface.chepcheta_user_interface.sixth_chep_panel.prep_msg('100лв')
    def change_reel_speed(self, selected_value, speed, **kwargs):
        if speed == 500:
            self.rn_game.settings.stop_first_reel_rate = speed
            self.rn_game.settings.stop_second_reel_rate = speed
            self.rn_game.settings.stop_third_reel_rate = speed
            self.rn_game.settings.stop_fourth_reel_rate = speed
            self.rn_game.settings.stop_fifth_reel_rate = speed
            self.rn_game.settings.check_for_win_rate = speed + 500
        elif speed == 1500:
            self.rn_game.settings.stop_first_reel_rate = speed
            self.rn_game.settings.stop_second_reel_rate = speed+1000
            self.rn_game.settings.stop_third_reel_rate = speed+2000
            self.rn_game.settings.stop_fourth_reel_rate = speed+3000
            self.rn_game.settings.stop_fifth_reel_rate = speed+4000
            self.rn_game.settings.check_for_win_rate = speed + 4500
        else:
            self.rn_game.settings.stop_first_reel_rate = speed
            self.rn_game.settings.stop_second_reel_rate = speed + 500
            self.rn_game.settings.stop_third_reel_rate = speed + 1000
            self.rn_game.settings.stop_fourth_reel_rate = speed + 1500
            self.rn_game.settings.stop_fifth_reel_rate = speed + 2000 
            self.rn_game.settings.check_for_win_rate = speed + 2500 

    def change_music_volume(self, selected_value, volume, **kwargs):
        self.rn_game.sound_mgr.change_volume(volume)




    