import random

from reel import Reel

class ReelMgr:
    def __init__(self, rn_game):
        self.rn_game = rn_game
        self.state = 'ideal'
        self.is_ready_to_start = True
        self.rolls = 0
        self.screen = rn_game.screen
        self.settings = rn_game.settings
        self.chep_mgr = rn_game.chep_mgr
        self.timers = rn_game.timers
        self.reels = list()

        reel_1 = Reel(self, 0, self.settings.first_reel_combination,self.settings.fake_first_reel_combination)
        reel_2 = Reel(self, 1, self.settings.second_reel_combination,self.settings.fake_second_reel_combination)
        reel_3 = Reel(self, 2, self.settings.third_reel_combination,self.settings.fake_third_reel_combination)
        reel_4 = Reel(self, 3, self.settings.forth_reel_combination,self.settings.fake_forth_reel_combination)
        reel_5 = Reel(self, 4, self.settings.fifth_reel_combination,self.settings.fake_fifth_reel_combination)

        self.reels.append(reel_1)
        self.reels.append(reel_2)
        self.reels.append(reel_3)
        self.reels.append(reel_4)
        self.reels.append(reel_5)
    
    def start_roll(self):
        self.rolls += 1
        self.rn_game.user_interface.is_demo_panel_active = False
        self.rn_game.user_interface.is_chepcheta_active = False
        self.timers.stop_chenge_win_line_anim_event_timer()
        self.rn_game.win_anim.stop()
        self.chep_mgr.cheps -= self.chep_mgr.chepche
        self.rn_game.user_interface.chepcheta_user_interface.chep_panel.prep_msg(str(self.chep_mgr.cheps)+self.chep_mgr.currency_symb)
        self.state = 'spining'
        
        for reel in self.reels:
            reel.state = 'spining'
            reel.fake_index = random.randrange(1,50)

            if not self.rn_game.event_mgr.is_in_free:
                reel.index = random.randrange(1,50)
            else:
                reel.index = random.choice([0,5,10,15])
        
        self.timers.start_first_reel_timer()
        self.timers.start_second_reel_timer()
        self.timers.start_third_reel_timer()
        self.timers.start_fourth_reel_timer()
        self.timers.start_fifth_reel_timer()
        self.timers.start_check_for_win_timer()