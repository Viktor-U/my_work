import json

class NVRam:
    def __init__(self):
        pass

    def writeInNVRam(rn_game):
        if rn_game.reels_mgr.rolls == 0:
            return
        cheps = rn_game.chep_mgr.cheps
        reels_img = list([list(),list(),list(),list(),list()])
        i = 0
        for reel in rn_game.reels_mgr.reels:
            for j in range(3):
                reels_img[i].append(reel.valid_reel_symbols[j])
            i += 1

        json_dict = {'cheps': cheps,
                     'reels_img' : reels_img}

        with open('nvram.json', 'w') as file:
            json.dump(json_dict, file, indent = 6) 
        


    def readFromNVRam(rn_game):
        data = None
        with open('nvram.json', 'r') as file:
            data = json.load(file) 
       
        rn_game.chep_mgr.cheps = data.get('cheps')
        
        symbols_img_list = data.get('reels_img')
        
        i = 0
        j = 0
        is_first = True

        for reel in rn_game.reels_mgr.reels:
            for symbol in reel.symbols:
                if is_first:
                    is_first = False
                else:
                    symbol[0] = reel.imgs[symbols_img_list[i][j]]
                    j+=1
            is_first = True
            i+=1
            j=0
