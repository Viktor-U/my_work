from border import Border
from panel import Panel

class ChepUI:
    def __init__(self, rn_game, user_interface):
        self.user_interface = user_interface
        #Win panel
        self.win_panel = Panel(rn_game, '0€', (0,0,0), 200)
        self.win_panel.rect.y = 750
        self.win_panel.rect.x = 1000
        self.win_panel.msg_image_rect.center = self.win_panel.rect.center

        #Chep panel
        self.chep_panel = Panel(rn_game, str(user_interface.chep_mgr.cheps) + '€', (0,0,0), 200)
        self.chep_panel.rect.y = 750
        self.chep_panel.msg_image_rect.center = self.chep_panel.rect.center

        # cash out splash screen
        self.spash_screen = Panel(rn_game, 'Do you want to  cash out:', (128,128,128), 800, 400)
        self.spash_screen.rect.y = 200
        self.spash_screen.rect.x = 200
        self.spash_screen.msg_image_rect.center = self.spash_screen.rect.center

        # cash out btn yes
        self.spash_yes_btn = Panel(rn_game, 'Yes', (100,200,128), 200, 80)
        self.spash_yes_btn.rect.y = 500
        self.spash_yes_btn.rect.x = 380
        self.spash_yes_btn.msg_image_rect.center = self.spash_yes_btn.rect.center
        
        # cash out btn no
        self.spash_no_btn = Panel(rn_game, 'No', (255,100,128), 200, 80)
        self.spash_no_btn.rect.y = 500
        self.spash_no_btn.rect.x = 620
        self.spash_no_btn.msg_image_rect.center = self.spash_no_btn.rect.center

        # chepcheta panel
        self.chepcheta_panel = Panel(rn_game, '', (28,28,28), 600, 100)
        self.chepcheta_panel.rect.y = 700
        self.chepcheta_panel.rect.x = 300
        self.chepcheta_panel.msg_image_rect.center = self.chepcheta_panel.rect.center
    
        # chepche panel
        self.zalog_chep_panel = Panel(rn_game, '1€', (28,28,28), 200)
        self.zalog_chep_panel.rect.y = 720
        self.zalog_chep_panel.rect.x = 500
        self.zalog_chep_panel.msg_image_rect.center = self.zalog_chep_panel.rect.center
    
        # chepche panel
        self.first_chep_panel = Panel(rn_game, '1€', (28,28,28), 200)
        self.first_chep_panel.rect.y = self.chepcheta_panel.rect.y
        self.first_chep_panel.rect.x = self.chepcheta_panel.rect.x
        self.first_chep_panel.msg_image_rect.center = self.first_chep_panel.rect.center
    
        # chepche panel
        self.second_chep_panel = Panel(rn_game, '2€', (28,28,28), 200)
        self.second_chep_panel.rect.y = self.chepcheta_panel.rect.y
        self.second_chep_panel.rect.x = self.chepcheta_panel.rect.x + 200
        self.second_chep_panel.msg_image_rect.center = self.second_chep_panel.rect.center
    
        # chepche panel
        self.third_chep_panel = Panel(rn_game, '5€', (28,28,28), 200)
        self.third_chep_panel.rect.y = self.chepcheta_panel.rect.y
        self.third_chep_panel.rect.x = self.chepcheta_panel.rect.x + 400
        self.third_chep_panel.msg_image_rect.center = self.third_chep_panel.rect.center
    
        # chepche panel
        self.fourth_chep_panel = Panel(rn_game, '10€', (28,28,28), 200)
        self.fourth_chep_panel.rect.y = self.chepcheta_panel.rect.y + 50
        self.fourth_chep_panel.rect.x = self.chepcheta_panel.rect.x
        self.fourth_chep_panel.msg_image_rect.center = self.fourth_chep_panel.rect.center
    
        # chepche panel
        self.fifth_chep_panel = Panel(rn_game, '50€', (28,28,28), 200)
        self.fifth_chep_panel.rect.y = self.chepcheta_panel.rect.y + 50
        self.fifth_chep_panel.rect.x = self.chepcheta_panel.rect.x + 200
        self.fifth_chep_panel.msg_image_rect.center = self.fifth_chep_panel.rect.center
    
        # chepche panel
        self.sixth_chep_panel = Panel(rn_game, '100€', (28,28,28), 200)
        self.sixth_chep_panel.rect.y = self.chepcheta_panel.rect.y + 50
        self.sixth_chep_panel.rect.x = self.chepcheta_panel.rect.x + 400
        self.sixth_chep_panel.msg_image_rect.center = self.sixth_chep_panel.rect.center

    def draw(self):
        self.win_panel.draw()
        self.chep_panel.draw()
    
        if self.user_interface.is_splash_active:
            self.spash_screen.draw()
            self.spash_yes_btn.draw()
            self.spash_no_btn.draw()
        
        if self.user_interface.is_chepcheta_active:
            self.chepcheta_panel.draw()
            self.first_chep_panel.draw()
            self.second_chep_panel.draw()
            self.third_chep_panel.draw()
            self.fourth_chep_panel.draw()
            self.fifth_chep_panel.draw()
            self.sixth_chep_panel.draw()
        else:
            self.zalog_chep_panel.draw()