class DemoMgr:
    def __init__(self, rn_game):
        self.reels_mgr = rn_game.reels_mgr
        self.rn_game = rn_game


    def do_demo (self,demo_matrix):

        self.reels_mgr.reels[0].combination = list([demo_matrix[2][0],demo_matrix[1][0],demo_matrix[0][0],0])
        self.reels_mgr.reels[1].combination = list([demo_matrix[2][1],demo_matrix[1][1],demo_matrix[0][1],0]) 
        self.reels_mgr.reels[2].combination = list([demo_matrix[2][2],demo_matrix[1][2],demo_matrix[0][2],0]) 
        self.reels_mgr.reels[3].combination = list([demo_matrix[2][3],demo_matrix[1][3],demo_matrix[0][3],0]) 
        self.reels_mgr.reels[4].combination = list([demo_matrix[2][4],demo_matrix[1][4],demo_matrix[0][4],0]) 

        self.reels_mgr.start_roll()
        for reel in self.reels_mgr.reels:
            reel.index = 0


    def toggle_demo_panel(self):
        if self.rn_game.user_interface.is_demo_panel_active:
            self.rn_game.user_interface.is_demo_panel_active = False
        else:
            self.rn_game.user_interface.is_demo_panel_active = True

    def first_symb_demo(self):
        demo_matrix = [[4,1,2,4,4],
                       [0,0,0,0,0],
                       [4,1,2,4,4]]
        self.do_demo(demo_matrix)

    def second_symb_demo(self):
        demo_matrix = [[3,4,4,4,4],
                       [1,1,1,1,1],
                       [3,4,4,4,4]]
        self.do_demo(demo_matrix)

    def third_symb_demo(self):
        demo_matrix = [[4,4,2,4,4],
                       [4,2,4,2,4],
                       [2,4,4,4,2]]
        self.do_demo(demo_matrix)

    def fourth_symb_demo(self):
        demo_matrix = [[3,4,4,4,3],
                       [4,3,4,3,4],
                       [4,4,3,4,4]]
        self.do_demo(demo_matrix)

    def fifth_symb_demo(self):
        demo_matrix = [[1,1,2,4,2],
                       [4,4,4,4,4],
                       [1,1,3,3,3]]
        self.do_demo(demo_matrix)
   
    def full_screen_demo(self):
        demo_matrix = [[4,4,4,4,4],
                       [4,4,4,4,4],
                       [4,4,4,4,4]]
        self.do_demo(demo_matrix)
    