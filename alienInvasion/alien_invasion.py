import sys
import random

import pygame

from settings import Settings
from game_stats import GameStats
from button import Button
from laser import Laser
from scoreboard import Scoreboard
from ship import Ship
from bullet import Bullet
from alien import Alien





class AlienInvasion:

    def __init__(self):
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullests = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.lasers = pygame.sprite.Group()

        self.spawn_alien_event = pygame.USEREVENT + 0 #Id 24
        pygame.time.set_timer(self.spawn_alien_event, self.settings.spawn_rate)

        self.new_level_timer = pygame.USEREVENT + 1 #Id 25
        pygame.time.set_timer(self.new_level_timer, 10000)

        
        self.laser_timer = pygame.USEREVENT + 2 #Id 25
        pygame.time.set_timer(self.laser_timer, 3000)

        self.play_button = Button(self, "Play")

    def run_game(self):
        
        while True:
            self._check_events()

            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self._update_lasers()
            

            self._update_screen()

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
            elif event.type == self.spawn_alien_event:
                self._create_fleet()
            elif event.type == self.new_level_timer:
                if self.settings.spawn_rate > 1000:
                    self.settings.spawn_rate -= 1000
                    self.settings.alien_speed += 0.3
                    self.settings.fleet_drop_speed += 0.20
                    pygame.time.set_timer(self.spawn_alien_event, self.settings.spawn_rate)
            elif event.type == self.laser_timer:
                self._fire_laser()

            
    def _check_play_button(self, mouse_pos):

        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked and not self.stats.game_active:
            self.stats.reset_stats()
            self.stats.game_active = True

            self.aliens.empty()

            self.bullests.empty()

            self._create_fleet()
            self.ship.center_ship()

        else:
            self.sb.prep_score()
        

    def _ship_hit(self):

        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1

            self.aliens.empty()
            self.bullests.empty()
            
        else:
            self.stats.game_active = False

            
    
    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True  
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
            

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False  
    
    def _fire_bullet(self):
        if len(self.bullests) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullests.add(new_bullet)

    def _fire_laser(self):
        if len(self.lasers) < self.settings.bullets_allowed and len(self.aliens) > 0:
            new_laser = Laser(self)
            self.lasers.add(new_laser)    

    def _update_lasers(self):
        self.lasers.update()
        for laser in self.lasers.copy():
            if laser.rect.top >= self.settings.screen_height:
                self.lasers.remove(laser)
        self._check_laser_ship_colliosons()

    def _update_bullets(self):
        self.bullests.update()
        for bullet in self.bullests.copy():
            if bullet.rect.bottom <= 0:
                self.bullests.remove(bullet)
        self._check_bullet_alien_colliosons()
        
    def _check_laser_ship_colliosons(self):
        if pygame.sprite.spritecollideany(self.ship, self.lasers):
            self._ship_hit()

    def _check_bullet_alien_colliosons(self):
        collisions = pygame.sprite.groupcollide(
                self.bullests, self.aliens, True, True)
        
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
        

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        
        self._check_aliens_bottom()

    def _create_fleet(self):
    
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - (2 * alien_height)
        number_aliens_x = available_space_x // (2 * alien_width)
            
        self._create_alien(random.choice(range(number_aliens_x)))
        
        
    def _create_alien(self, alien_number):
        alien = Alien(self)

        alien_width = alien.rect.width
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.rect.bottom = 0
    
        self.aliens.add(alien)
    
    def _check_aliens_bottom(self):
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction(alien)
                break
    
    def _change_fleet_direction(self, alien):
        alien.fleet_direction *= -1
    

    def _update_screen(self):
        self.screen.blit(self.settings.bg_resourse, (0,0))
        for bullet in self.bullests.sprites():
            bullet.blitme() 
        for laser in self.lasers.sprites():
            laser.blitme() 
        self.ship.blitme()    
        self.aliens.draw(self.screen)  

        self.sb.show_score()

        if not self.stats.game_active:
            self.play_button.draw_button()

        pygame.display.flip()

if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()