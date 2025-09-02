import pygame
import sys

from nvram import NVRam
from free import Free

class EventMgr:
    def __init__(self, rn_game):
        self.rn_game = rn_game
        self.reels_mgr = rn_game.reels_mgr
        self.chep_mgr = rn_game.chep_mgr
        self.timers = rn_game.timers
        self.is_in_free = False
        
        
    
    def check_events(self):

        events = pygame.event.get()
        for event in events:

            if event.type == pygame.QUIT:
                NVRam.writeInNVRam(self.rn_game)
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type >= pygame.USEREVENT:
                self._check_user_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_mouse_click_event(mouse_pos)
        if self.rn_game.settings_mgr.isActive:
            self.rn_game.settings_mgr.menu.update(events)

    def _check_keydown_events(self, event):
        if (event.key == pygame.K_SPACE and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche 
            and not self.rn_game.settings_mgr.isActive and not self.rn_game.user_interface.is_splash_active and not self.is_in_free):
            
            self.reels_mgr.start_roll()
        elif event.key == pygame.K_SPACE and self.reels_mgr.state == 'spining' and self.reels_mgr.is_ready_to_start :
            if(self.reels_mgr.reels[0].state != 'ideal'):
                self.timers.start_first_reel_timer(1)
            if(self.reels_mgr.reels[1].state != 'ideal'):
                self.timers.start_second_reel_timer(1)
            if(self.reels_mgr.reels[2].state != 'ideal'):
                self.timers.start_third_reel_timer(1)
            if(self.reels_mgr.reels[3].state != 'ideal'):
                self.timers.start_fourth_reel_timer(1)
            if(self.reels_mgr.reels[4].state != 'ideal'):
                self.timers.start_fifth_reel_timer(1)
                self.timers.start_check_for_win_timer(500)
        elif event.key == pygame.K_c and self.chep_mgr.cheps >= self.chep_mgr.chepche :
            self.rn_game.user_interface.is_splash_active = True
            self.rn_game.user_interface.is_demo_panel_active = False
            self.rn_game.user_interface.chepcheta_user_interface.spash_screen.prep_msg(f'Do you want to  cash out:{self.chep_mgr.cheps}{self.chep_mgr.currency_symb}')
        elif event.key == pygame.K_d:
            if(self.rn_game.user_interface.dep_user_interface.is_active):
                self.rn_game.user_interface.dep_user_interface.is_active = False
            else:
                self.rn_game.user_interface.dep_user_interface.is_active = True
            self.rn_game.dep_mgr.number = 0
            self.rn_game.dep_mgr.on_click_any()
        elif event.key == pygame.K_ESCAPE:
            NVRam.writeInNVRam(self.rn_game)
            sys.exit()


    
    def _check_mouse_click_event(self, mouse_pos):
        button_clicked = self.rn_game.user_interface.img_settings_rect.collidepoint(mouse_pos)
        demo_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button.rect.collidepoint(mouse_pos)
        demo_first_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_img_1.rect.collidepoint(mouse_pos)
        demo_second_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_img_2.rect.collidepoint(mouse_pos)
        demo_third_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_img_3.rect.collidepoint(mouse_pos)
        demo_fourth_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_img_4.rect.collidepoint(mouse_pos)
        demo_fifth_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_img_5.rect.collidepoint(mouse_pos)
        demo_full_screen_btn_click = self.rn_game.user_interface.demo_user_interface.demo_button_full_screen.rect.collidepoint(mouse_pos)
        spash_yes_btn_click = self.rn_game.user_interface.chepcheta_user_interface.spash_yes_btn.rect.collidepoint(mouse_pos)
        spash_no_btn_click = self.rn_game.user_interface.chepcheta_user_interface.spash_no_btn.rect.collidepoint(mouse_pos)
        zalog_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.zalog_chep_panel.rect.collidepoint(mouse_pos)
        first_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.first_chep_panel.rect.collidepoint(mouse_pos)
        second_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.second_chep_panel.rect.collidepoint(mouse_pos)
        third_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.third_chep_panel.rect.collidepoint(mouse_pos)
        fourth_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.fourth_chep_panel.rect.collidepoint(mouse_pos)
        fifth_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.fifth_chep_panel.rect.collidepoint(mouse_pos)
        sixth_chep_panel_btn_click = self.rn_game.user_interface.chepcheta_user_interface.sixth_chep_panel.rect.collidepoint(mouse_pos)
        dep_btn_1_click = self.rn_game.user_interface.dep_user_interface.dep_button_1.rect.collidepoint(mouse_pos)
        dep_btn_2_click = self.rn_game.user_interface.dep_user_interface.dep_button_2.rect.collidepoint(mouse_pos)
        dep_btn_3_click = self.rn_game.user_interface.dep_user_interface.dep_button_3.rect.collidepoint(mouse_pos)
        dep_btn_4_click = self.rn_game.user_interface.dep_user_interface.dep_button_4.rect.collidepoint(mouse_pos)
        dep_btn_5_click = self.rn_game.user_interface.dep_user_interface.dep_button_5.rect.collidepoint(mouse_pos)
        dep_btn_6_click = self.rn_game.user_interface.dep_user_interface.dep_button_6.rect.collidepoint(mouse_pos)
        dep_btn_7_click = self.rn_game.user_interface.dep_user_interface.dep_button_7.rect.collidepoint(mouse_pos)
        dep_btn_8_click = self.rn_game.user_interface.dep_user_interface.dep_button_8.rect.collidepoint(mouse_pos)
        dep_btn_9_click = self.rn_game.user_interface.dep_user_interface.dep_button_9.rect.collidepoint(mouse_pos)
        dep_btn_0_click = self.rn_game.user_interface.dep_user_interface.dep_button_0.rect.collidepoint(mouse_pos)
        dep_btn_AC_click = self.rn_game.user_interface.dep_user_interface.dep_button_AC.rect.collidepoint(mouse_pos)
        dep_btn_del_click = self.rn_game.user_interface.dep_user_interface.dep_button_del.rect.collidepoint(mouse_pos)
        dep_btn_add_click = self.rn_game.user_interface.dep_user_interface.dep_button_add.rect.collidepoint(mouse_pos)

        if(button_clicked):
            if self.rn_game.settings_mgr.isActive:
                self.rn_game.settings_mgr.isActive = False
            else:
                self.rn_game.settings_mgr.isActive = True
        elif demo_btn_click and self.reels_mgr.state == 'ideal' and not self.rn_game.user_interface.is_splash_active:
            self.rn_game.demo_mgr.toggle_demo_panel()
        elif(demo_first_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.first_symb_demo()
        elif(demo_second_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.second_symb_demo()
        elif(demo_third_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.third_symb_demo()
        elif(demo_fourth_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.fourth_symb_demo()
        elif(demo_fifth_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.fifth_symb_demo()
        elif(demo_full_screen_btn_click and self.reels_mgr.state == 'ideal' and self.chep_mgr.cheps >= self.chep_mgr.chepche
                and self.rn_game.user_interface.is_demo_panel_active ):
            self.rn_game.demo_mgr.full_screen_demo()
        elif(spash_yes_btn_click and self.rn_game.user_interface.is_splash_active):
            self.chep_mgr.cash_out()
        elif(spash_no_btn_click and self.rn_game.user_interface.is_splash_active):
            self.rn_game.user_interface.is_splash_active = False
        elif(zalog_chep_panel_btn_click and not self.rn_game.user_interface.is_chepcheta_active):
            self.rn_game.user_interface.is_chepcheta_active = True    
        elif(first_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(1)    
        elif(second_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(2)        
        elif(third_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(5)       
        elif(fourth_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(10)    
        elif(fifth_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(50)      
        elif(sixth_chep_panel_btn_click and self.rn_game.user_interface.is_chepcheta_active):
            self.chep_mgr.change_chepche(100)
        elif(dep_btn_0_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_0()
        elif(dep_btn_1_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_1()
        elif(dep_btn_2_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_2()    
        elif(dep_btn_3_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_3()    
        elif(dep_btn_4_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_4()    
        elif(dep_btn_5_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_5()    
        elif(dep_btn_6_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_6()    
        elif(dep_btn_7_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_7()    
        elif(dep_btn_8_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_8()    
        elif(dep_btn_9_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_9()    
        elif(dep_btn_AC_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_AC()    
        elif(dep_btn_del_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_del()    
        elif(dep_btn_add_click and self.rn_game.user_interface.dep_user_interface.is_active):
            self.rn_game.dep_mgr.click_btn_add()    



    def _check_user_events(self, event):

        match event.type:   
            case self.timers.stop_first_reel_event:
                self.reels_mgr.reels[0].state = 'stoping'
                self.reels_mgr.chep_mgr.display_matrix[0] = self.reels_mgr.reels[0].valid_reel_symbols
            case self.timers.stop_second_reel_event:
                self.reels_mgr.reels[1].state = 'stoping'
                self.chep_mgr.display_matrix[1] = self.reels_mgr.reels[1].valid_reel_symbols
            case self.timers.stop_third_reel_event:
                self.reels_mgr.reels[2].state = 'stoping'
                self.chep_mgr.display_matrix[2] = self.reels_mgr.reels[2].valid_reel_symbols
            case self.timers.stop_forth_reel_event:
                self.reels_mgr.reels[3].state = 'stoping'
                self.chep_mgr.display_matrix[3] = self.reels_mgr.reels[3].valid_reel_symbols
            case self.timers.stop_fifth_reel_event:
                self.reels_mgr.reels[4].state = 'stoping'
                self.chep_mgr.display_matrix[4] = self.reels_mgr.reels[4].valid_reel_symbols
            case self.timers.check_for_win_event:
                self.chep_mgr.check_for_wins()
                self.timers.start_chenge_win_line_anim_event_timer()
                self.reels_mgr.is_ready_to_start = True
            case self.timers.chenge_win_line_anim_event:
                self.rn_game.win_anim.change_index()
            case self.timers.free_game_event:
                self.rn_game.free.do_roll()
                print("doo")