from server.src.app.game_state.game_board import GameBoard
from server.src.app.game_state.task_card import TaskCard
from .constants import MAX_PLAYERS

import string

class GameInstance:
    """
    Represents a game instance. Contains the game code, the players, and the roles assigned to each player.
    Enables basic infomration about a lobby and subsequnet game to be stored and accessed easily by the flask event logic.
    """
    def __init__(self, game_code):
        self.game_code = game_code
        self.max_players = MAX_PLAYERS

        self.player_names = [] # [player_name]
        self.player_roles = {} # {player_name: role}

    def game_is_full(self) -> bool:
        return len(self.player_names) == self.max_players
    
    def player_count(self) -> int:
        return len(self.player_names)
    
    def add_player(self, player) -> bool:
        """
        Add a player to the game instance.
        return: True if the player was added, False if the game is full.
        """
        if self.game_is_full():
            print('Game is full.')
            return False
    
        self.player_names.append(player)
        return True
    
    def has_player(self, player_name) -> bool:
        """
        Check if a player is in the game instance.
        return: True if the player is in the game, False otherwise.
        """
        return player_name in self.player_names

    def players(self) -> list:
        return self.player_names
    
    def has_player(self, player_name) -> bool:
        return player_name in self.player_names
    
    def assign_role(self, player_name: string, role: string) -> bool:
        """
        Assign a role to a player in the game instance.
        param player_name: The name of the player to assign the role to (must be part of the game).
        param role: The role to assign to the player.
        return: True if the role was assigned, False if the player is not in the game.
        """
        if self.has_player(player_name):
            self.player_roles[player_name] = role
            return True
        return False
    
    def get_role(self, player_name) -> string:
        """
        Get the role assigned to a player in the game instance.
        param player_name: The name of the player to get the role of.
        return: The role assigned to the player, or None if the player is not in the game.
        """
        return self.player_roles.get(player_name, None)
    
    def remove_player(self, player_name) -> bool:
        """
        Remove a player from the game instance. Remove the player's role if they have one.
        param player_name: The name of the player to remove.
        return: True if the player was removed, False if the player is not in the game.
        """
        if self.has_player(player_name):
            self.player_names.remove(player_name)

            if player_name in self.player_roles:
                del self.player_roles[player_name]
            
            return True
        return False