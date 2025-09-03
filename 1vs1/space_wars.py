import sys
import pygame

from settings import Settings
from laser import Laser
from power_block import PowerBlock
from timers import Timers
from player_blue import PlayerBlue
from player_red import PlayerRed
from label import Label
from random_power_generator import RandomGenerator
from sound_mgr import SoundMgr

class SpaceWars:
    #Game init
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.player_win = True
        self.red_power = "none"
        self.blue_power = "none"

        self.screen = pygame.display.set_mode(
                      (self.settings.screen_width,
                       self.settings.screen_height))
        pygame.display.set_caption("Star Wars")
        
        self.play_button = Label(self, "Play new game")

        self.timers = Timers(self)
        self.random_generator = RandomGenerator(self)
        self.sound_mgr = SoundMgr(self)
        self.red_player = PlayerRed(self)
        self.blue_player = PlayerBlue(self)
        self.red_lasers = pygame.sprite.Group()
        self.blue_lasers = pygame.sprite.Group()

        self.power_blocks = pygame.sprite.Group()


        self.timers._start_spawn_power_block_timer()

        
    #Game main loop
    def run_game(self):
        while True:
            self._check_events()
            self._update_all_data()
    
    

#========================Events functions start============================#
    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == self.timers.spawn_power_block_event:
                self._create_power_block()
            elif event.type == self.timers.hide_random_generator_event:
                self.random_generator.is_need_to_draw = False
                self._is_need_to_give_power()
            elif event.type == self.timers.stoping_spin_first_event:
                self.random_generator.stop_spining_first()
            elif event.type == self.timers.stoping_spin_second_event:
                self.random_generator.stop_spining_second()
            elif event.type == self.timers.stoping_spin_third_event:
                self.random_generator.stop_spining_last()
            elif event.type == self.timers.blue_clear_power_event:
                self.blue_power = "none"
                self.blue_player.laser_limit = self.settings.laser_limit
            elif event.type == self.timers.red_clear_power_event:
                self.red_power = "none"
                self.red_player.laser_limit = self.settings.laser_limit
        
    def _check_keydown_events(self, event):
        if event.key == pygame.K_DOWN:
            self._fire_red_laser()
        if event.key == pygame.K_RIGHT:
            self.red_player.moving_right = True
        if event.key == pygame.K_LEFT:
            self.red_player.moving_left = True  
        if event.key == pygame.K_w:
            self._fire_blue_laser()
        if event.key == pygame.K_d:
            self.blue_player.moving_right = True
        if event.key == pygame.K_a:
            self.blue_player.moving_left = True  

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.red_player.moving_right = False
        if event.key == pygame.K_LEFT:
            self.red_player.moving_left = False  
        if event.key == pygame.K_d:
            self.blue_player.moving_right = False
        if event.key == pygame.K_a:
            self.blue_player.moving_left = False  

    def _check_play_button(self, mouse_pos):

        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked and self.player_win:
            self.sound_mgr.start_bg_music()
            self.player_win = False
            
            self.red_lasers.empty()
            self.blue_lasers.empty()

            self.red_player.center_ship()
            self.blue_player.center_ship()

            self.power_blocks.empty()

            self.timers._start_spawn_power_block_timer()
#========================Events functions end============================#
    
#========================Update data start===============================#
    def _update_all_data(self):
        if not self.player_win:
            self.red_player.update()
            self.blue_player.update()
            self.power_blocks.update()
            self._update_lasers()
        self._update_screen()



    def _update_screen(self):#draw all objects
        self.screen.blit(self.settings.bg_resourse, (0,0))
        self.red_player.blitme()
        self.blue_player.blitme()
        self.random_generator.draw()
        for laser in self.red_lasers.sprites():
            laser.blitme()
        for laser in self.blue_lasers.sprites():
            laser.blitme()
        for block in self.power_blocks.sprites():
            block.blitme()
        if self.player_win:
            if(self.player_win == "red"):
                self._create_explosion(self.blue_player)
            elif(self.player_win == "blue"):
                self._create_explosion(self.red_player)
            
            self.screen.blit(self.settings.black_screen_resourse, (0,0))
            self._create_win_panel(self.player_win)
            self.play_button.draw_label()
            

        pygame.display.flip()

    def _update_lasers(self):
        self.blue_lasers.update()
        for laser in self.blue_lasers.copy():
            if laser.rect.top >= 800:
                self.blue_lasers.remove(laser)
        self.red_lasers.update()
        for laser in self.red_lasers.copy():
            if laser.rect.bottom <= 0:
                self.red_lasers.remove(laser)
        self._check_laser_player_coliosons()
        self._check_laser_random_block_coliosons()
        self._check_laser_random_generator_colision()
#========================Update data end===============================#

#=======================Create functions start=========================#
    def _create_win_panel(self, player_color):
        if player_color == True:
            return
        win_panel = Label(self, f"{player_color.upper()}  WIN!")
        win_panel.rect.top = 200
        win_panel.msg_image_rect.top = 210
        win_panel.draw_label()
    
    def _create_explosion(self, player):

        self.explosion_image = self.settings.explosion_resourse
        self.explosion_rect = self.explosion_image.get_rect()     

        self.explosion_rect.center = player.rect.center
        self.screen.blit(self.explosion_image, self.explosion_rect)

    def _create_power_block(self):
        if len(self.power_blocks) < 1:
            power_block = PowerBlock(self)
            self.power_blocks.add(power_block)
#=======================Create functions end=========================#

#=======================Check for colisions function start===========#
    def _check_laser_player_coliosons(self):
        
        is_have_winner = False

        if pygame.sprite.spritecollideany(self.red_player, self.blue_lasers):
            self.player_win = "blue"
            self.sound_mgr.start_sound()
            is_have_winner = True
            for laser in self.blue_lasers:
                self.blue_lasers.remove(laser)
                break

        if pygame.sprite.spritecollideany(self.blue_player, self.red_lasers):
            is_have_winner = True
            self.sound_mgr.start_sound()
            self.player_win = "red"
            for laser in self.red_lasers:
                self.red_lasers.remove(laser)
                break

        if is_have_winner :
            self._end_game()

    def _check_laser_random_block_coliosons(self):
        if self.power_blocks:
            power_block_center = self.power_blocks.sprites()[0].rect.center

        collisions_red = pygame.sprite.groupcollide(
                self.red_lasers, self.power_blocks, True, True) 
        
        collisions_blue = pygame.sprite.groupcollide(
                self.blue_lasers, self.power_blocks, True, True)     

        if collisions_red:
            self.random_generator.border_color = (255,0,0)
            self.random_generator.player = "red"
        elif collisions_blue:
            self.random_generator.border_color = (0,0,255)
            self.random_generator.player = "blue"

        if collisions_red or collisions_blue:
            self.timers._start_spawn_power_block_timer()  
            self.timers._start_stoping_spin_first_timer()
            self.timers._start_stoping_spin_second_timer()
            self.timers._start_stoping_spin_third_timer()
            self.timers._start_hide_random_generator_timer()
            self.random_generator.is_need_to_draw = True
            self.random_generator.rect.center =  power_block_center
            self.random_generator.state = "spining"

    def _check_laser_random_generator_colision(self):
        if pygame.sprite.spritecollideany(self.random_generator, self.red_lasers) and self.random_generator.is_need_to_draw:
            for laser in self.red_lasers:
                self.red_lasers.remove(laser)
                break
        if pygame.sprite.spritecollideany(self.random_generator, self.blue_lasers) and self.random_generator.is_need_to_draw:
            for laser in self.blue_lasers:
                self.blue_lasers.remove(laser)
                break
#=======================Check for colisions function end===========#
    
    def _end_game(self):
        self.timers._stop_spawn_power_block_timer()
        if self.random_generator.state != "none":
            
            self.timers._stop_stoping_spin_first_timer()
            self.timers._stop_stoping_spin_second_timer()
            self.timers._stop_stoping_spin_third_timer()
            self.timers._stop_hide_random_generator_timer()
            
            self.random_generator.power = "none"
            self.blue_power = "none"
            self.red_power = "none"
            self.blue_player.laser_limit = self.settings.laser_limit
            self.red_player.laser_limit = self.settings.laser_limit


    
    def _fire_red_laser(self):
        if self.red_player.laser_limit > len(self.red_lasers) and not self.player_win:
            laser = Laser(self, self.red_player)
            if self.red_power == "big laser":
                laser.get_power_bigger_laser()


            self.red_lasers.add(laser)

    def _fire_blue_laser(self):
        if self.blue_player.laser_limit > len(self.blue_lasers) and not self.player_win:
            laser = Laser(self, self.blue_player)
            if self.blue_power == "big laser":
                laser.get_power_bigger_laser()


            self.blue_lasers.add(laser)

    def _is_need_to_give_power(self):
        if self.random_generator.player == "blue":

            if self.random_generator.power == 0 :
                self.blue_power = "big laser"
            elif self.random_generator.power == 1:
                self.blue_power = "triple laser"
                self.blue_player.laser_limit = 3
            elif self.random_generator.power == 2:
                self.player_win = "blue"
                self._end_game()

            self.timers._start_blue_clear_power_timer()

        elif self.random_generator.player == "red":

            if self.random_generator.power == 0 :
                self.red_power = "big laser"
            elif self.random_generator.power == 1:
                self.red_power = "triple laser"
                self.red_player.laser_limit = 3
            elif self.random_generator.power == 2:
                self.player_win = "red"
                self._end_game()

            self.timers._start_red_clear_power_timer()
            

#============================class SpaceWars END======================
        



if __name__ == "__main__":
    sw = SpaceWars()
    sw.run_game()