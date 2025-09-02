class WinAnim:
    def __init__(self, rn_game):
        self.img = rn_game.settings.win_anim_resourse
        self.screen = rn_game.screen
        self.rn_game = rn_game
        self.img_rect = self.img.get_rect()
        self.line_index = 1
        self.isActive = False
        self.wins_count = 0
    
        
        self.reels = rn_game.reels_mgr.reels
        self.img_list = list()

        
    #wins -- list of lists with [0] = size, [1] = symbol , [2] = line
    def start(self, wins):
        self.isActive = True
        isPlaySound = False
        self.wins_count = len(wins)
        
        for win_line in wins:
            if(win_line[0] == 5):
                isPlaySound = True
            anims_for_line = list()
            
            if win_line[2] <= 3:
                for i in range(win_line[0]):
                    anims_for_line.append(self.reels[i].rects[win_line[2]])
            elif win_line[2] == 4:
                j = 1
                j_go_up = False
                for i in range(win_line[0]):
                    anims_for_line.append(self.reels[i].rects[j])
                    if j == 3:
                        j_go_up = True
                    
                    if j_go_up:
                        j-=1
                    else:
                        j+=1

            elif win_line[2] == 5:
                j = 3
                j_go_down = False
                for i in range(win_line[0]):
                    anims_for_line.append(self.reels[i].rects[j])

                    if j == 1:
                        j_go_down = True
                    
                    if j_go_down:
                        j+=1
                    else:
                        j-=1
            self.img_list.append(anims_for_line)

        if isPlaySound:
            self.rn_game.sound_mgr.start_lol_sound()
        
    def stop(self):
        self.img_list = list()
        self.line_index = 0
        self.isActive = False

    def change_index(self):
        
        if self.line_index < self.wins_count:
            self.line_index += 1
        else:
            self.line_index = 1


    def draw(self):
        if self.img_list:
            for rect in self.img_list[self.line_index - 1]:
                self.img_rect.center = rect.center
                self.screen.blit(self.img,self.img_rect)        



