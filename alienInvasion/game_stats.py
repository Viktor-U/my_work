class GameStats:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        self.game_active = False


    def reset_stats(self):
        self.ships_left = self.settings.ship_limit - 1
        self.score = 0
        self.settings.spawn_rate = 4000
        self.settings.alien_speed = 1
        self.settings.fleet_drop_speed = 0.10
