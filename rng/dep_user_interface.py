from panel import Panel

class DepUI:
    def __init__(self, rn_game, user_interface):

        self.is_active = False
        self.user_interface  = user_interface
        #wall
        self.wall = Panel(rn_game, '', (0,0,0), 1200, 800)

        
        #Dep panel
        self.dep_panel = Panel(rn_game, '', (102,102,102), 400, 625)
        self.dep_panel.rect.y = 90
        self.dep_panel.rect.x = 400
        
        #Dep input
        self.dep_input = Panel(rn_game, '0', (0,0,0), 300)
        self.dep_input.rect.y = self.dep_panel.rect.y + 50
        self.dep_input.rect.x = self.dep_panel.rect.x + 50
        self.dep_input.msg_image_rect.midleft = self.dep_input.rect.midleft

        #Dep button 1
        self.dep_button_1 = Panel(rn_game, '1', (64,64,64), 90,90)
        self.dep_button_1.rect.y = self.dep_input.rect.y + 60
        self.dep_button_1.rect.x = self.dep_input.rect.x + 5
        self.dep_button_1.msg_image_rect.center = self.dep_button_1.rect.center

        #Dep button 2
        self.dep_button_2 = Panel(rn_game, '2', (64,64,64), 90,90)
        self.dep_button_2.rect.y = self.dep_input.rect.y + 60
        self.dep_button_2.rect.x = self.dep_input.rect.x + 105
        self.dep_button_2.msg_image_rect.center = self.dep_button_2.rect.center

        #Dep button 3
        self.dep_button_3 = Panel(rn_game, '3', (64,64,64), 90,90)
        self.dep_button_3.rect.y = self.dep_input.rect.y + 60
        self.dep_button_3.rect.x = self.dep_input.rect.x + 205
        self.dep_button_3.msg_image_rect.center = self.dep_button_3.rect.center

        #Dep button 4
        self.dep_button_4 = Panel(rn_game, '4', (64,64,64), 90, 90)
        self.dep_button_4.rect.y = self.dep_input.rect.y + 60 + 90 + 10
        self.dep_button_4.rect.x = self.dep_input.rect.x + 5
        self.dep_button_4.msg_image_rect.center = self.dep_button_4.rect.center

        #Dep button 5
        self.dep_button_5 = Panel(rn_game, '5', (64,64,64), 90, 90)
        self.dep_button_5.rect.y = self.dep_input.rect.y + 60 + 90 + 10
        self.dep_button_5.rect.x = self.dep_input.rect.x + 105
        self.dep_button_5.msg_image_rect.center = self.dep_button_5.rect.center

        #Dep button 6
        self.dep_button_6 = Panel(rn_game, '6', (64,64,64), 90, 90)
        self.dep_button_6.rect.y = self.dep_input.rect.y + 60 + 90 + 10
        self.dep_button_6.rect.x = self.dep_input.rect.x + 205
        self.dep_button_6.msg_image_rect.center = self.dep_button_6.rect.center

        #Dep button 7
        self.dep_button_7 = Panel(rn_game, '7', (64,64,64), 90, 90)
        self.dep_button_7.rect.y = self.dep_input.rect.y + 60 + 180 + 20
        self.dep_button_7.rect.x = self.dep_input.rect.x + 5
        self.dep_button_7.msg_image_rect.center = self.dep_button_7.rect.center

        #Dep button 8
        self.dep_button_8 = Panel(rn_game, '8', (64,64,64), 90, 90)
        self.dep_button_8.rect.y = self.dep_input.rect.y + 60 + 180 + 20
        self.dep_button_8.rect.x = self.dep_input.rect.x + 105
        self.dep_button_8.msg_image_rect.center = self.dep_button_8.rect.center

        #Dep button 9
        self.dep_button_9 = Panel(rn_game, '9', (64,64,64), 90, 90)
        self.dep_button_9.rect.y = self.dep_input.rect.y + 60 + 180 + 20
        self.dep_button_9.rect.x = self.dep_input.rect.x + 205
        self.dep_button_9.msg_image_rect.center = self.dep_button_9.rect.center

        #Dep button 0
        self.dep_button_0 = Panel(rn_game, '0', (64,64,64), 90, 90)
        self.dep_button_0.rect.y = self.dep_input.rect.y + 60 + 270 + 30
        self.dep_button_0.rect.x = self.dep_input.rect.x + 105
        self.dep_button_0.msg_image_rect.center = self.dep_button_0.rect.center
        
        #Dep button CA
        self.dep_button_AC = Panel(rn_game, 'AC', (64,64,64), 90, 90)
        self.dep_button_AC.rect.y = self.dep_input.rect.y + 60 + 270 + 30
        self.dep_button_AC.rect.x = self.dep_input.rect.x + 5
        self.dep_button_AC.msg_image_rect.center = self.dep_button_AC.rect.center
        
        #Dep button del
        self.dep_button_del = Panel(rn_game, 'del', (64,64,64), 90, 90)
        self.dep_button_del.rect.y = self.dep_input.rect.y + 60 + 270 + 30
        self.dep_button_del.rect.x = self.dep_input.rect.x + 205
        self.dep_button_del.msg_image_rect.center = self.dep_button_del.rect.center

        #Dep button add
        self.dep_button_add = Panel(rn_game, 'Deposit', (64,64,64), 290, 60)
        self.dep_button_add.rect.y = self.dep_input.rect.y + 60 + 360 + 40
        self.dep_button_add.rect.x = self.dep_input.rect.x + 5
        self.dep_button_add.msg_image_rect.center = self.dep_button_add.rect.center


    def draw(self):
        if self.is_active:
            self.dep_panel.draw()
            self.dep_input.draw()
            self.dep_button_1.draw()
            self.dep_button_2.draw()
            self.dep_button_3.draw()
            self.dep_button_4.draw()
            self.dep_button_5.draw()
            self.dep_button_6.draw()
            self.dep_button_7.draw()
            self.dep_button_8.draw()
            self.dep_button_9.draw()
            self.dep_button_0.draw()
            self.dep_button_AC.draw()
            self.dep_button_del.draw()
            self.dep_button_add.draw()
        
