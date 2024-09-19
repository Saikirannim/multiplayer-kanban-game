# imports

class GameBoard:
    def __init__(self, board_grid, players, curr_turn, task_cards):
        self.board_grid = board_grid
        self.players = players
        self.curr_turn = curr_turn
        self.task_cards = task_cards

    def get_board_grid(self):
        return self.board_grid
    
    def get_players(self):
        return self.players
    
    def get_curr_turn(self):
        return self.curr_turn
    
    def get_task_cards(self):
        return self.task_cards
    
    def move_player(self, player, steps):
        pass

    def render_board(self):
        pass

    def end_turn(self):
        pass

