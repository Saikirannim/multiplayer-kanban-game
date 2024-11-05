# imports

class TurnIndicator:
    def __init__(self, players):
        self.players = players
        self.current_index = 0

    def get_current_player(self):
        return self.players[self.current_index]
    
    def update_turn(self, player):
        self.current_player = player

    def set_next_player(self):
        self.current_index = (self.current_index + 1) % len(self.players)
        