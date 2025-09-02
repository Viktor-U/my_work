from panel import Panel

class DemoUI:
    def __init__(self, rn_game, user_interface):

        self.user_interface  = user_interface

        #Demo button
        self.demo_button = Panel(rn_game, 'Demo', (0,102,50), 150)
        self.demo_button.rect.y = 20
        self.demo_button.rect.x = 1000
        self.demo_button.msg_image_rect.center = self.demo_button.rect.center

        #Demo panel 
        self.demo_panel = Panel(rn_game, '',(0,102,50), 340, 400)
        self.demo_panel.rect.y = 0
        self.demo_panel.rect.x = 430
        
        #Demo button first Symb
        self.demo_button_img_1 = Panel(rn_game, 'Star', (0,128,0), 150)
        self.demo_button_img_1.rect.y = self.demo_panel.rect.y + 10
        self.demo_button_img_1.rect.x = self.demo_panel.rect.x + 10 
        self.demo_button_img_1.msg_image_rect.center = self.demo_button_img_1.rect.center
        
        #Demo button second Symb
        self.demo_button_img_2 = Panel(rn_game, 'Shild', (0,128,0), 150)
        self.demo_button_img_2.rect.y = self.demo_panel.rect.y + 10
        self.demo_button_img_2.rect.x = self.demo_panel.rect.x + 170
        self.demo_button_img_2.msg_image_rect.center = self.demo_button_img_2.rect.center
        
        #Demo button third Symb
        self.demo_button_img_3 = Panel(rn_game, 'Ship', (0,128,0), 150)
        self.demo_button_img_3.rect.y = self.demo_panel.rect.y + 70
        self.demo_button_img_3.rect.x = self.demo_panel.rect.x + 10 
        self.demo_button_img_3.msg_image_rect.center = self.demo_button_img_3.rect.center
        
        #Demo button fourth Symb
        self.demo_button_img_4 = Panel(rn_game, 'Block', (0,128,0), 150)
        self.demo_button_img_4.rect.y = self.demo_panel.rect.y + 70
        self.demo_button_img_4.rect.x = self.demo_panel.rect.x + 170
        self.demo_button_img_4.msg_image_rect.center = self.demo_button_img_4.rect.center
        
        #Demo button fifth Symb
        self.demo_button_img_5 = Panel(rn_game, 'Laser', (0,128,0), 150)
        self.demo_button_img_5.rect.y = self.demo_panel.rect.y + 130
        self.demo_button_img_5.rect.x = self.demo_panel.rect.x + 10 
        self.demo_button_img_5.msg_image_rect.center = self.demo_button_img_5.rect.center
        
        #Demo full screen 
        self.demo_button_full_screen = Panel(rn_game, 'Screen', (0,128,0), 150)
        self.demo_button_full_screen.rect.y = self.demo_panel.rect.y + 130
        self.demo_button_full_screen.rect.x = self.demo_panel.rect.x + 170 
        self.demo_button_full_screen.msg_image_rect.center = self.demo_button_full_screen.rect.center
        

    def draw(self):
        self.demo_button.draw()
        
        if self.user_interface.is_demo_panel_active:
            self.demo_panel.draw()
            self.demo_button_img_1.draw()
            self.demo_button_img_2.draw()
            self.demo_button_img_3.draw()
            self.demo_button_img_4.draw()
            self.demo_button_img_5.draw()
            self.demo_button_full_screen.draw()