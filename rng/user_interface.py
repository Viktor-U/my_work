from border import Border
from panel import Panel
from demo_user_interface import DemoUI
from chepcheta_user_interface import ChepUI
from dep_user_interface import DepUI

class UI:
    def __init__(self, rn_game):
        self.settings = rn_game.settings
        self.rn_game = rn_game
        self.chep_mgr = rn_game.chep_mgr
        self.screen = rn_game.screen
        self.is_demo_panel_active = False
        self.border = Border(self)
        self.is_splash_active = False
        self.is_chepcheta_active = False
        self.demo_user_interface = DemoUI(rn_game, self)
        self.dep_user_interface = DepUI(rn_game, self)
        self.chepcheta_user_interface = ChepUI(rn_game, self)
        self.is_need_to_draw_free = False
        self.is_need_to_draw_free_count = False


        #Settings icon
        self.img_settings = self.settings.settings_resourse
        self.img_settings_rect = self.img_settings.get_rect()

        #free panel
        self.free_panel = Panel(rn_game, f'You win 0 free', (0,0,0), 500, 500)
        self.free_panel.rect.y = 150
        self.free_panel.rect.x = 350
        self.free_panel.msg_image_rect.center = self.free_panel.rect.center
        
        #free panel
        self.free_count_panel = Panel(rn_game, f'5', (0,0,0), 50)
        self.free_count_panel.rect.y = 50
        self.free_count_panel.rect.x = 50
        self.free_count_panel.msg_image_rect.center = self.free_count_panel.rect.center

        

    
    def draw(self):
        self.border.draw()


        self.demo_user_interface.draw()
        self.chepcheta_user_interface.draw()
        self.dep_user_interface.draw()
        if self.is_need_to_draw_free:
            self.free_panel.draw()
        if self.is_need_to_draw_free_count:
            self.free_count_panel.draw()
        
        self.screen.blit(self.img_settings, self.img_settings_rect)