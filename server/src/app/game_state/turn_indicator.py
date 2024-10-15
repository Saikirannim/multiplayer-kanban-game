# imports

class TurnIndicator:
    def __init__(self, current_player):
        self.current_player = current_player

    def get_current_player(self) -> str:
        return self.current_player
    
    def update_turn(self, player):
        self.current_player = player
        