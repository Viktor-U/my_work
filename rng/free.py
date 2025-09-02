class Free:
    def __init__(self, rn_game):
        self.times = 1
        self.free_times = 5
        self.rn_game = rn_game
        

    def start_free(self):
        self.rn_game.timers.start_free_game_event_timer()
        self.rn_game.user_interface.is_need_to_draw_free = True
        self.rn_game.event_mgr.is_in_free = True
        reels = self.rn_game.reels_mgr.reels
        self.rn_game.user_interface.free_panel.prep_msg(f'You win {self.free_times} free')
        self.rn_game.user_interface.is_need_to_draw_free_count = True

        reels[0].combination = self.rn_game.settings.free_first_reel_combination
        reels[1].combination = self.rn_game.settings.free_second_reel_combination
        reels[2].combination = self.rn_game.settings.free_third_reel_combination
        reels[3].combination = self.rn_game.settings.free_forth_reel_combination
        reels[4].combination = self.rn_game.settings.free_fifth_reel_combination
       
        reels[0].real_combination = self.rn_game.settings.free_first_reel_combination
        reels[1].real_combination = self.rn_game.settings.free_second_reel_combination
        reels[2].real_combination = self.rn_game.settings.free_third_reel_combination
        reels[3].real_combination = self.rn_game.settings.free_forth_reel_combination
        reels[4].real_combination = self.rn_game.settings.free_fifth_reel_combination

        reels[0].fake_combination = self.rn_game.settings.free_fake_first_reel_combination
        reels[1].fake_combination = self.rn_game.settings.free_fake_second_reel_combination
        reels[2].fake_combination = self.rn_game.settings.free_fake_third_reel_combination
        reels[3].fake_combination = self.rn_game.settings.free_fake_forth_reel_combination
        reels[4].fake_combination = self.rn_game.settings.free_fake_fifth_reel_combination
        

    def do_roll(self):
        if (self.times > self.free_times):
            self.rn_game.timers.stop_free_game_event_timer()
            self.times = 0
            self.rn_game.event_mgr.is_in_free = False
            self.on_end()
            return
        self.rn_game.user_interface.is_need_to_draw_free = False
        self.rn_game.user_interface.free_count_panel.prep_msg(f'{self.free_times - self.times}')
        self.times += 1
        self.rn_game.chep_mgr.cheps += self.rn_game.chep_mgr.chepche
        self.rn_game.reels_mgr.start_roll()

    def on_end(self):
        reels = self.rn_game.reels_mgr.reels
        self.rn_game.user_interface.is_need_to_draw_free_count = False
        reels[0].combination = self.rn_game.settings.first_reel_combination
        reels[1].combination = self.rn_game.settings.second_reel_combination
        reels[2].combination = self.rn_game.settings.third_reel_combination
        reels[3].combination = self.rn_game.settings.forth_reel_combination
        reels[4].combination = self.rn_game.settings.fifth_reel_combination
        reels[0].real_combination = self.rn_game.settings.first_reel_combination
        reels[1].real_combination = self.rn_game.settings.second_reel_combination
        reels[2].real_combination = self.rn_game.settings.third_reel_combination
        reels[3].real_combination = self.rn_game.settings.forth_reel_combination
        reels[4].real_combination = self.rn_game.settings.fifth_reel_combination
        reels[0].fake_combination = self.rn_game.settings.fake_first_reel_combination
        reels[1].fake_combination = self.rn_game.settings.fake_second_reel_combination
        reels[2].fake_combination = self.rn_game.settings.fake_third_reel_combination
        reels[3].fake_combination = self.rn_game.settings.fake_forth_reel_combination
        reels[4].fake_combination = self.rn_game.settings.fake_fifth_reel_combination