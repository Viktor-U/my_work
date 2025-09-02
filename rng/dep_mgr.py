class DepMgr:
    def __init__(self, rn_game):
        self.rn_game = rn_game
        self.number = 0

    def click_btn_1(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 1
        else:
            result = str(self.number) + '1'
            self.number = int(result)
        self.on_click_any()

    def click_btn_2(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 2
        else:
            result = str(self.number) + '2'
            self.number = int(result)
        self.on_click_any()

    def click_btn_3(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 3
        else:
            result = str(self.number) + '3'
            self.number = int(result)
        self.on_click_any()

    def click_btn_4(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 4
        else:
            result = str(self.number) + '4'
            self.number = int(result)
        self.on_click_any()

    def click_btn_5(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 5
        else:
            result = str(self.number) + '5'
            self.number = int(result)
        self.on_click_any()

    def click_btn_6(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 6
        else:
            result = str(self.number) + '6'
            self.number = int(result)
        self.on_click_any()

    def click_btn_7(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 7
        else:
            result = str(self.number) + '7'
            self.number = int(result)
        self.on_click_any()

    def click_btn_8(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 8
        else:
            result = str(self.number) + '8'
            self.number = int(result)
        self.on_click_any()

    def click_btn_9(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 9
        else:
            result = str(self.number) + '9'
            self.number = int(result)
        self.on_click_any()

    def click_btn_0(self):
        if self.validate(): 
            return
        
        if self.number == 0:
            self.number = 0
        else:
            result = str(self.number) + '0'
            self.number = int(result)
        self.on_click_any()

    def click_btn_AC(self):
        self.number = 0
        self.on_click_any()

    def click_btn_del(self):
        if self.number < 10:
            self.number = 0
        else:
            result = str(self.number)[:-1]
            self.number = int(result)
        self.on_click_any()

    def click_btn_add(self):
        self.rn_game.chep_mgr.dep(self.number)
        self.number = 0
        self.on_click_any()

    def on_click_any(self):
        self.rn_game.user_interface.dep_user_interface.dep_input.prep_msg(str(self.number), 'left')

    def validate(self):
        if len(str(self.number)) == 8:
            return True
        else:
            return False