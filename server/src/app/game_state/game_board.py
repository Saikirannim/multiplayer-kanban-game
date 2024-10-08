# imports
from server.src.app.game_state import turn_indicator
from server.src.app.game_state import scoreboard
from server.src.app.game_state import square

class GameBoard:
    def __init__(self, players, curr_turn, task_cards):
        self.round = 1
        self.board_grid = [
            square(False, False, [0, 0]), square(False, False, [1, 0]), square(True, False, [2, 0]), square(False,  False, [3, 0]), square(False, False, [4, 0]), square(False,  False, [5, 0]),
            square(False, False, [0, 1]), square(False, True, [1, 1]), square(False, True, [2, 1]), square(False, True, [3, 1]), square(False, True, [4, 1]), square(False, False, [5, 1]),
            square(False, False, [0, 2]), square(False, False, [1, 2]), square(False, False, [2, 2]), square(False, False, [3, 2]), square(False, False, [4, 2]), square(True, False, [5, 2]),
            square(True, False, [0, 3]), square(False, False, [1, 3]), square(False, False, [2, 3]), square(False, False, [3, 3]), square(False, False, [4, 3]), square(False, False, [5, 3]),
            square(False, False, [0, 4]), square(False, True, [1, 4]), square(False, True, [2, 4]), square(False, True, [3, 4]), square(False, True, [4, 4]), square(False, False, [5, 4]),
            square(False, False, [0, 5]), square(False, False, [1, 5]), square(False, False, [2, 5]), square(True, False, [3, 5]), square(False, False, [4, 5]), square(False, False, [5, 5]) 
        ]
        self.players = players
        self.curr_turn = curr_turn
        self.task_cards = task_cards
        self.turn_indicator = turn_indicator.TurnIndicator(players[curr_turn])
        self.scoreboard = scoreboard.Scoreboard(task_cards, [], [])

    def get_board_grid(self):
        return self.board_grid
    
    def get_players(self):
        return self.players
    
    def get_curr_turn(self):
        return self.curr_turn
    
    def get_task_cards(self):
        return self.task_cards
    
    def get_round(self):
        return self.round
    
    def move_player(self, player, steps):
        for i in range(steps):
            # check if the player is at a corner
            if player.get_position() == (0, 0):
                player.set_position((0, 1))
            elif player.get_position() == (0, 5):
                player.set_position((1, 5))
            elif player.get_position() == (5, 5):
                player.set_position((5, 4))
            elif player.get_position() == (5, 0):
                player.set_position((4, 0))
            # check if the player is at a side
            elif player.get_position()[0] == 0:
                player.set_position((0, player.get_position()[1] - 1))
            elif player.get_position()[0] == 5:
                player.set_position((5, player.get_position()[1] + 1))
            elif player.get_position()[1] == 0:
                player.set_position((player.get_position()[0] + 1, 0))
            elif player.get_position()[1] == 5:
                player.set_position((player.get_position()[0] - 1, 5))
            

    def render_board(self):
        pass

    def end_turn(self):
        # end the current players turn and move to the next player
        self.curr_turn = (self.curr_turn + 1) % len(self.players)
        self.turn_indicator.update_turn(self.players[self.curr_turn])
        # check if all the players have had a turn and move to next round
        if self.curr_turn == 0:
            self.round += 1

    def check_win(self):
        # check if the game has been won
        return self.scoreboard.is_complete()
    
    def check_loss(self):
        # check if the game has been lost
        return self.round == 12
