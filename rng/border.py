import pygame

class Border:

    def __init__(self,rn_game):
        self.screen = rn_game.screen
        self.screen_rect = rn_game.screen.get_rect()
        self.settings = rn_game.settings

        self.top_rect = pygame.Rect(85,90,
                                    self.settings.horizontal_border_width,
                                    self.settings.horizontal_border_height)
        self.bottom_rect = pygame.Rect(85,710,
                                    self.settings.horizontal_border_width,
                                    self.settings.horizontal_border_height)
        self.bottom_rect = pygame.Rect(85,710,
                                    self.settings.horizontal_border_width,
                                    self.settings.horizontal_border_height)
        self.bottom_rect = pygame.Rect(85,705,
                                    self.settings.horizontal_border_width,
                                    self.settings.horizontal_border_height)
        self.left_rect = pygame.Rect(85,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
        self.right_rect = pygame.Rect(1110,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
        self.first_mid_rect = pygame.Rect(290,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
        self.second_mid_rect = pygame.Rect(495,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
        self.third_mid_rect = pygame.Rect(700,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
        self.furth_mid_rect = pygame.Rect(905,90,
                                    self.settings.verticale_border_width,
                                    self.settings.verticale_border_height)
    def draw(self):
        self.screen.fill(self.settings.border_color, self.top_rect)
        self.screen.fill(self.settings.border_color, self.bottom_rect)
        self.screen.fill(self.settings.border_color, self.left_rect)
        self.screen.fill(self.settings.border_color, self.right_rect)
        self.screen.fill(self.settings.border_color, self.first_mid_rect)
        self.screen.fill(self.settings.border_color, self.second_mid_rect)
        self.screen.fill(self.settings.border_color, self.third_mid_rect)
        self.screen.fill(self.settings.border_color, self.furth_mid_rect)
        