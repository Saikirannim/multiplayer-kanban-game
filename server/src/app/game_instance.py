from server.src.app.game_state.game_board import GameBoard
from server.src.app.game_state.task_card import TaskCard
from .constants import MAX_PLAYERS

class GameInstance:
    def __init__(self, game_code):
        self.game_code = game_code
        self.max_players = MAX_PLAYERS

        self.player_names = []

    def game_is_full(self) -> bool:
        return len(self.player_names) == self.max_players
    
    def player_count(self) -> int:
        return len(self.player_names)
    
    def add_player(self, player) -> bool:
        if self.game_is_full():
            print('Game is full.')
            return False
    
        self.player_names.append(player)
        return True
    
    def has_player(self, player_name) -> bool:
        return player_name in self.player_names

    def players(self) -> list:
        return self.player_names
    
    def has_player(self, player_name) -> bool:
        return player_name in self.player_names
    
    def remove_player(self, player_name) -> bool:
        if self.has_player(player_name):
            self.player_names.remove(player_name)
            return True
        return False