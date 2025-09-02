import pygame
import random

class Reel:
    def __init__(self, rn_game, number, combination, fake_combination):

        self.screen = rn_game.screen
        self.settings = rn_game.settings
        self.state = 'ideal'
        self.number = number
        self.combination = combination
        self.real_combination = combination
        self.fake_combination = fake_combination
        self.times_counter = 0

        self.valid_reel_symbols = list([0,0,0])

        self.reel_size = 205

        self.imgs = list()
        self.rects = list()
        self.symbols = list()
        self.fake_index = 0
        self.index = 0
        

        self.row_0_rect = pygame.Rect(90+self.reel_size * number,-105,200,200)
        self.row_1_rect = pygame.Rect(90+self.reel_size * number,95,200,200)
        self.row_2_rect = pygame.Rect(90+self.reel_size * number,300,200,200)
        self.row_3_rect = pygame.Rect(90+self.reel_size * number,505,200,200)
        self.rects.append(self.row_0_rect)
        self.rects.append(self.row_1_rect)
        self.rects.append(self.row_2_rect)
        self.rects.append(self.row_3_rect)

        self.imgs.append(self.settings.img_1)
        self.imgs.append(self.settings.img_2)
        self.imgs.append(self.settings.img_3)
        self.imgs.append(self.settings.img_4)
        self.imgs.append(self.settings.img_5)

        for i in range(4):
            self.symbols.append(list([self.imgs[random.randrange(0,4)],self.rects.copy()[i]]))


    def draw(self):
        self.screen.blit(self.symbols[0][0], self.symbols[0][1])
        self.screen.blit(self.symbols[1][0], self.symbols[1][1])
        self.screen.blit(self.symbols[2][0], self.symbols[2][1])
        self.screen.blit(self.symbols[3][0], self.symbols[3][1])

    
    def update(self):
        if self.state == 'stoping':
            self.update_last_times()
            return
        if self.state == 'ideal' and self.symbols[1][1].y == 95:
            self.times_counter = 0
            return

        for symb in self.symbols:
            symb[1].y +=70
        if self.rects[3].y >= 710:
            self.symbols[3][0] = self.symbols[2][0]
            self.symbols[3][1].y = 505
            self.symbols[2][0] = self.symbols[1][0]
            self.symbols[2][1].y = 300
            self.symbols[1][0] = self.symbols[0][0]
            self.symbols[1][1].y = 95
            self.symbols[0][0] = self.imgs[self.fake_combination[self.fake_index]]
            self.symbols[0][1].y = -105
            self.valid_reel_symbols[0] = self.imgs.index(self.symbols[1][0])
            self.valid_reel_symbols[1] = self.imgs.index(self.symbols[2][0])
            self.valid_reel_symbols[2] = self.imgs.index(self.symbols[3][0])
            if self.fake_index != 50:
                self.fake_index += 1
            else:
                self.fake_index = 0
 
    def update_last_times(self):
            
            if(self.times_counter == 4):
                self.state = "ideal"
                self.combination = self.real_combination
                return

            
            for symb in self.symbols:
                symb[1].y +=60
            if self.rects[3].y >= 710:
                self.symbols[3][0] = self.symbols[2][0]
                self.symbols[3][1].y = 505
                self.symbols[2][0] = self.symbols[1][0]
                self.symbols[2][1].y = 300
                self.symbols[1][0] = self.symbols[0][0]
                self.symbols[1][1].y = 95
                self.symbols[0][0] = self.imgs[self.combination[self.index]]
                self.symbols[0][1].y = -105
                self.valid_reel_symbols[0] = self.imgs.index(self.symbols[1][0])
                self.valid_reel_symbols[1] = self.imgs.index(self.symbols[2][0])
                self.valid_reel_symbols[2] = self.imgs.index(self.symbols[3][0])
                self.times_counter += 1
                if self.index != 50:
                    self.index += 1
                else:
                    self.index = 0


            
            
            
            
            
            
            