import pygame
import random

class RandomGenerator:

    def __init__(self, sw_game):
        self.screen = sw_game.screen
        self.screen_rect = sw_game.screen.get_rect()
        self.settings = sw_game.settings
        self.is_need_to_draw = False
        self.state = "none"

        #self.combination_list = [[0,0,0],[1,1,1],[2,2,2]] win combination
        self.combination_list = [[0,0,0],[1,1,1],[2,2,1],[0,0,0],[1,1,1],[2,2,2],[0,0,0],[1,1,1],[2,2,0],[1,2,2],[0,0,1],[1,2,2],[0,0,1]]
        self.power = "none"
        self.player = "none"

        self.bg_width, self.bg_height = 160,50
        self.frame_color = (0,0,0)
        self.rect = pygame.Rect(0,0,self.bg_width, self.bg_height)
        self.rect.center = self.screen_rect.center

        self.inside_border_width, self.inside_border_height = 5,50

        self.border_width, self.border_height = 170,60
        self.border_color = (0,0,0)
        

        self.power_list = list()

        #first_power
        self.first_power_img = self.settings.first_power_resourse
        self.power_list.append(self.first_power_img)
        #second_power
        self.second_power_img = self.settings.second_power_resourse
        self.power_list.append(self.second_power_img)

        #third_power
        self.third_power_img = self.settings.third_power_resourse
        self.power_list.append(self.third_power_img)




    def draw(self):
        if self.is_need_to_draw:
            self.border_rect = pygame.Rect(self.rect.x - 5, 370, self.border_width,self.border_height)
            self.f_inside_border_rect = pygame.Rect(self.rect.x +50, 375, self.inside_border_width, self.inside_border_height)
            self.s_inside_border_rect = pygame.Rect(self.rect.x +105, 375, self.inside_border_width, self.inside_border_height)
            self.screen.fill(self.border_color, self.border_rect)
            self.screen.fill(self.frame_color, self.rect)
            self.screen.fill(self.border_color, self.f_inside_border_rect)
            self.screen.fill(self.border_color, self.s_inside_border_rect)

            self.first_rect = self.first_power_img.get_rect()
            self.first_rect.x = self.rect.x 
            self.first_rect.y = 375
            self.second_rect = self.first_power_img.get_rect()
            self.second_rect.x = self.rect.x + 55
            self.second_rect.y = 375
            self.third_rect = self.first_power_img.get_rect()
            self.third_rect.x = self.rect.x + 110
            self.third_rect.y = 375

            if self.state == "spining":
                self.first_frame_img  = random.choice(self.power_list)
                self.second_frame_img = random.choice(self.power_list)
                self.third_frame_img  = random.choice(self.power_list)
            elif self.state == "stop_first":
                self.second_frame_img = random.choice(self.power_list)
                self.third_frame_img  = random.choice(self.power_list)
            elif self.state == "stop_second":
                self.third_frame_img  = random.choice(self.power_list)
            elif self.state == "stoped":
                pass

            self.screen.blit(self.first_frame_img,  self.first_rect)
            self.screen.blit(self.second_frame_img, self.second_rect)
            self.screen.blit(self.third_frame_img,  self.third_rect)
        


    def stop_spining_first(self):
        self.state = "stop_first"
        self.final_combination = random.choice(self.combination_list)
        if self.final_combination[0] == self.final_combination[1] and self.final_combination[1] == self.final_combination[2]:
            self.power = self.final_combination[0]
        else:
            self.power = "none"

        self.first_frame_img = self.power_list[self.final_combination[0]]

    def stop_spining_second(self):
        self.state = "stop_second"
        self.second_frame_img = self.power_list[self.final_combination[1]]

    def stop_spining_last(self):
        self.state = "stoped"
        self.third_frame_img = self.power_list[self.final_combination[2]]


