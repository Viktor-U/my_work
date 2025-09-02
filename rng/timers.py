import pygame

class Timers:
    def __init__(self, rn_game):

        self.settings = rn_game.settings

        self.stop_first_reel_event = pygame.USEREVENT + 0 #Id 24
        self.stop_second_reel_event = pygame.USEREVENT + 1 #Id 25
        self.stop_third_reel_event = pygame.USEREVENT + 2 #Id 26
        self.stop_forth_reel_event = pygame.USEREVENT + 3 #Id 27
        self.stop_fifth_reel_event = pygame.USEREVENT + 4 #Id 28
        self.check_for_win_event = pygame.USEREVENT + 5 #Id 29
        self.chenge_win_line_anim_event = pygame.USEREVENT + 6 #Id 30
        self.free_game_event = pygame.USEREVENT + 7 #Id 31


    def start_first_reel_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.stop_first_reel_event, self.settings.stop_first_reel_rate, 1)
        else:
            pygame.time.set_timer(self.stop_first_reel_event, time_ms, 1)
    
    def stop_first_reel_timer(self):
        pygame.time.set_timer(self.stop_first_reel_event, 0)



    def start_second_reel_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.stop_second_reel_event, self.settings.stop_second_reel_rate, 1)
        else:
            pygame.time.set_timer(self.stop_second_reel_event, time_ms, 1)
    
    
    def stop_second_reel_timer(self):
        pygame.time.set_timer(self.stop_second_reel_event, 0)



    def start_third_reel_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.stop_third_reel_event, self.settings.stop_third_reel_rate, 1)
        else:
            pygame.time.set_timer(self.stop_third_reel_event, time_ms, 1)
    
    def stop_third_reel_timer(self):
        pygame.time.set_timer(self.stop_third_reel_event, 0)



    def start_fourth_reel_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.stop_forth_reel_event, self.settings.stop_fourth_reel_rate, 1)
        else:
            pygame.time.set_timer(self.stop_forth_reel_event, time_ms, 1)

    def stop_fourth_reel_timer(self):
        pygame.time.set_timer(self.stop_forth_reel_event, 0)



    def start_fifth_reel_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.stop_fifth_reel_event, self.settings.stop_fifth_reel_rate, 1)
        else:
            pygame.time.set_timer(self.stop_fifth_reel_event, time_ms, 1)

    def stop_fifth_reel_timer(self):
        pygame.time.set_timer(self.stop_fifth_reel_event, 0)



    def start_check_for_win_timer(self, time_ms = 0 ):
        if time_ms == 0:
            pygame.time.set_timer(self.check_for_win_event, self.settings.check_for_win_rate, 1)
        else:
            pygame.time.set_timer(self.check_for_win_event, time_ms, 1)
    def stop_check_for_win_timer(self):
        pygame.time.set_timer(self.check_for_win_event, 0)



    def start_chenge_win_line_anim_event_timer(self):
        pygame.time.set_timer(self.chenge_win_line_anim_event, 1000)
    
    def stop_chenge_win_line_anim_event_timer(self):
        pygame.time.set_timer(self.chenge_win_line_anim_event, 0)



    def start_free_game_event_timer(self):
        pygame.time.set_timer(self.free_game_event, 6000)
    
    def stop_free_game_event_timer(self):
        pygame.time.set_timer(self.free_game_event, 0)
