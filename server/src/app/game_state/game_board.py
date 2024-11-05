# imports
from server.src.app.game_state import turn_indicator
from server.src.app.game_state import scoreboard
from server.src.app.game_state import square
from . player import Player
from .turn_indicator import TurnIndicator

class GameBoard:
    STARTING_POSITIONS = {
        'Planner': 0,
        'Developer': 5,
        'Tester': 10,
        'Deployer': 15
    }

    def __init__(self):
        self.squares = [i for i in range(20)] #list of carpet squares
        #self.players = [] #List to hold the players
        #self.current_player_index = 0
        self.players = {}
        self.turn_indicator = None
        self.current_dice_value = None

    def add_player(self, player_name, role):
        if player_name not in self.players:
            starting_position = self.STARTING_POSITIONS.get(role, 0)
            player = Player(player_name, role, starting_position)
            self.players[player_name] = player
            if len(self.players) == 4:  # Assuming 4 players are required to start the game
                self._set_turn_order()
    
    def remove_player(self, player_name):
        if player_name in self.players:
            del self.players[player_name]
            # Update the turn indicator if the player list changes
            if self.turn_indicator:
                self.turn_indicator.update_players(list(self.players.keys()))

    def is_valid_move(self, current_position, target_position):
        if self.current_dice_value is None:
            return False;
        distance = (target_position - current_position) % len(self.squares)
        return 1 <= distance <= self.current_dice_value

    def _set_turn_order(self):
        # Set the playing order based on roles: planner, developer, tester, deployer
        roles_priority = ["Planner", "Developer", "Tester", "Deployer"]
        sorted_players = sorted(self.players.values(), key=lambda p: roles_priority.index(p.role))
        self.turn_indicator = TurnIndicator([player.name for player in sorted_players])

    def set_roll_dice(self, dice):
        self.current_dice_value = dice

    def get_current_player(self):
        if self.turn_indicator is None:
            return None
        return self.turn_indicator.get_current_player()

    def set_next_player(self):
        if self.turn_indicator is not None:
            self.turn_indicator.set_next_player()
    
    def get_player_by_name(self, player_name):
        return self.players.get(player_name, None)

    def move_player(self, player_name, target_position):
        if player_name in self.players:
            player = self.players[player_name]
            if self.is_valid_move(player.position, target_position):
                player.move_to_position(target_position)
                return True
        return False

    # def __init__(self, players, curr_turn, task_cards):
    #     self.round = 1
    #     self.moves = 0
    #     self.actions = 3
    #     self.board_grid = []
    #     for _ in range(20):
    #         self.board_grid.append(square.Square(False))
    #     self.players = players
    #     self.curr_turn = curr_turn
    #     self.task_cards = task_cards
    #     self.turn_indicator = turn_indicator.TurnIndicator(players[curr_turn])
    #     self.scoreboard = scoreboard.Scoreboard(task_cards, [], [])

    # method to play the game
    def play_game(self):
        while not self.check_win() and not self.check_loss():
            # get the current player
            player = self.players[self.curr_turn]
            # have the player take an action
            # player moves

            # player picks up a task card

            # player completes a task card

            # player uses ability
            
            # end the players turn
            self.end_turn()
        if self.check_win():
            print('Game won')
        else:
            print('Game lost')

    def get_board_grid(self) -> list:	
        return self.board_grid
    
    def get_players(self) -> list:
        return self.players
    
    def get_curr_turn(self) -> int:
        return self.curr_turn
    
    def get_task_cards(self) -> list:
        return self.task_cards
    
    def get_round(self) -> int:
        return self.round
    
    # def move_player(self, player, index):
    #     if self.moves == 0 and self.actions > 0:
    #         self.actions -= 1
    #         # move the player to the new index
    #         self.moves += 1
    #         player.set_position(index)
    #     elif self.moves > 1 and self.actions == 0:
    #         raise ValueError("Player has no actions left")
    #     else :
    #         # move the player to the new index
    #         self.moves += 1
    #         player.set_position(index)


    def render_board(self):
        pass

    def end_turn(self):
        # end the current players turn and move to the next player
        self.curr_turn = (self.curr_turn + 1) % len(self.players)
        self.turn_indicator.update_turn(self.players[self.curr_turn])
        # check if all the players have had a turn and move to next round
        if self.curr_turn == 0:
            self.round += 1
        # reset the player check for move action
        self.moves = 0

    def check_win(self) -> bool:
        # check if the game has been won
        return self.scoreboard.is_complete()
    
    def check_loss(self) -> bool:
        # check if the game has been lost
        return self.round == 12
    