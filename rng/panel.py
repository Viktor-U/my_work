import pygame.font

class Panel:
    
    def __init__(self, rn_game, msg, color, width, height=50 ):
        self.screen = rn_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width, self.height = width, height
        self.panel_color = color
        self.text_color = (255,255,255)
        self.font = pygame.font.SysFont(None, 48)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        

        self.prep_msg(msg)

    def prep_msg(self, msg, position = 'center'):
        self.msg = msg
        self.msg_image = self.font.render(msg, True, self.text_color, self.panel_color)
        self.msg_image_rect = self.msg_image.get_rect()
        if position == 'center':
            self.msg_image_rect.center = self.rect.center
        elif position == 'left':
            self.msg_image_rect.midleft = self.rect.midleft
    
    def draw(self):
        self.screen.fill(self.panel_color, self.rect)
        if (self.msg != ''):
            self.screen.blit(self.msg_image, self.msg_image_rect)