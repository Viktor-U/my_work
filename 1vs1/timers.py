import pygame


class Timers:
    def __init__(self, sw_game):

        self.settings = sw_game.settings

        self.spawn_power_block_event = pygame.USEREVENT + 0 #Id 24
        self.hide_random_generator_event = pygame.USEREVENT + 1#Id 25
        self.stoping_spin_first_event = pygame.USEREVENT + 2#Id 26
        self.stoping_spin_second_event = pygame.USEREVENT + 3#Id 27
        self.stoping_spin_third_event = pygame.USEREVENT + 4#Id 28
        self.red_clear_power_event = pygame.USEREVENT + 5#Id 29
        self.blue_clear_power_event = pygame.USEREVENT + 6#Id 30

    def _start_spawn_power_block_timer(self):
        pygame.time.set_timer(self.spawn_power_block_event, self.settings.spawn_power_block_rate, 1)
    
    def _stop_spawn_power_block_timer(self):
        pygame.time.set_timer(self.spawn_power_block_event, 0)



    def _start_hide_random_generator_timer(self):
        pygame.time.set_timer(self.hide_random_generator_event, self.settings.hide_random_generator_rate, 1)

    def _stop_hide_random_generator_timer(self):
        pygame.time.set_timer(self.hide_random_generator_event, 1, 1)



    def _start_stoping_spin_first_timer(self):
        pygame.time.set_timer(self.stoping_spin_first_event, self.settings.stoping_first_rate, 1)
    
    def _stop_stoping_spin_first_timer(self):
        pygame.time.set_timer(self.stoping_spin_first_event, 0,1)



    def _start_stoping_spin_second_timer(self):
        pygame.time.set_timer(self.stoping_spin_second_event, self.settings.stoping_second_rate, 1)
    
    def _stop_stoping_spin_second_timer(self):
        pygame.time.set_timer(self.stoping_spin_second_event, 0,1)



    def _start_stoping_spin_third_timer(self):
        pygame.time.set_timer(self.stoping_spin_third_event, self.settings.stoping_last_rate, 1)
    
    def _stop_stoping_spin_third_timer(self):
        pygame.time.set_timer(self.stoping_spin_third_event, 0,1)


    def _start_red_clear_power_timer(self):
        pygame.time.set_timer(self.red_clear_power_event, self.settings.clear_power_rate,1)

    def _start_blue_clear_power_timer(self):
        pygame.time.set_timer(self.blue_clear_power_event, self.settings.clear_power_rate,1)


