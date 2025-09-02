
import pygame

from nvram import NVRam
from settings import Settings
from settings_mgr import SettingsMgr
from timers import Timers
from chep_mgr import ChepMgr
from event_mgr import EventMgr
from draw_mgr import DrawMgr
from reels_mgr import ReelMgr
from user_interface import UI
from win_anim import WinAnim
from sound_mgr import SoundMgr
from demo_mgr import DemoMgr
from dep_mgr import DepMgr
from free import Free


class Game:
    #Game init
    def __init__(self):
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
                  (self.settings.screen_width,
                   self.settings.screen_height))
        pygame.display.set_caption("Space Wars")

        self.timers         = Timers(self)
        self.chep_mgr       = ChepMgr(self, 0)
        self.reels_mgr      = ReelMgr(self)
        NVRam.readFromNVRam(self)
        self.draw_mgr       = DrawMgr(self)
        self.user_interface = UI(self)
        self.settings_mgr   = SettingsMgr(self)
        self.win_anim       = WinAnim(self)
        self.sound_mgr      = SoundMgr(self)
        self.event_mgr      = EventMgr(self)
        self.demo_mgr       = DemoMgr(self)
        self.dep_mgr        = DepMgr(self)
        self.free           = Free(self)

    #Game main loop
    def run_game(self):
        while True:
            self.event_mgr.check_events()
            self.draw_mgr.update_all_data()


if __name__ == "__main__":
    rng = Game()
    rng.run_game()