from free import Free

class ChepMgr:
    def __init__(self, rn_game, cheps):
        self.cheps = cheps
        self.chepche = 1
        self.rn_game = rn_game
        self.display_matrix = list([list(),list(),list(),list(),list()])
        self.currency_symb = '€'

    def change_chepche(self, new_chepche):
        self.chepche = new_chepche
        self.rn_game.user_interface.is_chepcheta_active = False    
        self.rn_game.user_interface.chepcheta_user_interface.zalog_chep_panel.prep_msg(f'{new_chepche}{self.currency_symb}')

    def cash_out(self):
        self.cheps = 0
        self.rn_game.user_interface.is_splash_active = False
        self.rn_game.user_interface.chepcheta_user_interface.chep_panel.prep_msg(str(self.cheps)+self.currency_symb)
    
    def dep(self, amount):
        self.cheps = amount
        self.rn_game.user_interface.chepcheta_user_interface.chep_panel.prep_msg(str(self.cheps)+self.currency_symb)

    def check_for_wins(self):

        lines = list([list(),list(),list(),list(),list()])

        #list of lists with [0] = size, [1] = symbol , [2] = line
        wins = list()
        current_cheps = 0
        self._extract_symbols_in_lines(lines)
        self._search_for_wins_in_lines(lines, wins)
        current_cheps = self._calculate_cheps(wins)
        self.wins = wins
        self.cheps += current_cheps
        if wins:
           self.rn_game.win_anim.start(wins)
        self.rn_game.user_interface.chepcheta_user_interface.win_panel.prep_msg(str(current_cheps)+self.currency_symb)
        self.rn_game.reels_mgr.state = 'ideal'

    def _extract_symbols_in_lines(self, lines):
        i = 0
        i_go_up = False
        j = 2
        j_go_down = False
        for reel in self.display_matrix:
            lines[0].append(reel[0])
            lines[1].append(reel[1])
            lines[2].append(reel[2])
            lines[3].append(reel[i])
            lines[4].append(reel[j])

            if i == 2:
                i_go_up = True
            if j == 0:
                j_go_down = True

            if i_go_up:
                i-=1
            else:
                i+=1
            
            if j_go_down:
                j+=1
            else:
                j-=1

    def _search_for_wins_in_lines(self, lines, wins):
        line_n = 1
        for line in lines:

            if line[0] == line[1] and line[1] == line[2]:
                win_info_list = list([0,0,0])
                if line[2] == line[3]:
                    if line[3] == line[4]:
                        win_info_list[0] = 5
                    else:
                        win_info_list[0] = 4
                else:
                    win_info_list[0] = 3
                win_info_list[1] = line[0]
                win_info_list[2] = line_n
                wins.append(win_info_list)

            line_n+=1
    
    def _calculate_cheps(self, wins):
        current_cheps = 0
        if wins :
            for win in wins:

                symbol_cheps = 0
                line_size_credit = 0

                if win[1] == 0:
                    symbol_cheps = 1
                elif win[1] == 1:
                    symbol_cheps = 2
                elif win[1] == 2:
                    symbol_cheps = 4
                elif win[1] == 3:
                    self.rn_game.free.start_free()
                elif win[1] == 4:
                    symbol_cheps = 60

                if win[0] == 3:
                    line_size_credit = 1
                elif win[0] == 4:
                    line_size_credit = 2
                elif win[0] == 5:
                    line_size_credit = 10

                current_cheps += symbol_cheps * line_size_credit * self.chepche

        return current_cheps