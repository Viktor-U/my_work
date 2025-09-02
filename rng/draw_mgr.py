import pygame

class DrawMgr:
    def __init__(self, rn_game):
        self.rn_game = rn_game
        self.reels_mgr = rn_game.reels_mgr
        self.settings = rn_game.settings
        self.chep_mgr = rn_game.chep_mgr
        self.screen = rn_game.screen


        self.background_rect = pygame.Rect(85,90,
                        self.settings.horizontal_border_width, 
                        self.settings.verticale_border_height)
        self.top_rect = self.settings.top_bg_resourse.get_rect()
        self.bot_rect = self.settings.bottom_bg_resourse.get_rect()
        self.bot_rect.y = 705    


    def update_all_data(self):
        self._update_screen()
        self._update_reels()

    def _update_screen(self):#draw all objects
        self.screen.blit(self.settings.bg_resourse, (0,0))
        self.screen.blit(self.settings.border_background_resourse, self.background_rect)
        for reel in self.reels_mgr.reels:
            reel.draw()
        self.rn_game.win_anim.draw()
        self.screen.blit(self.settings.top_bg_resourse, self.top_rect)
        self.screen.blit(self.settings.bottom_bg_resourse, self.bot_rect)
        self.rn_game.user_interface.draw()
        if self.rn_game.settings_mgr.isActive:
            self.rn_game.settings_mgr.menu.draw(self.screen)

        pygame.display.flip()
    
    def _update_reels(self):
        for reel in self.reels_mgr.reels:
            reel.update()
