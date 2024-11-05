# imports
from server.src.app.game_state import turn_indicator
from server.src.app.game_state import scoreboard
from server.src.app.game_state import square
from server.src.app.game_state import player
from server.src.app.game_state import dice

class GameBoard:
    def __init__(self, players, curr_turn, task_cards):
        self.round = 1
        self.moves = 0
        self.actions = 3
        self.dice = dice.Dice()
        self.board_grid = []
        for _ in range(20):
            self.board_grid.append(square.Square(False))
        self.players = players
        self.curr_turn = curr_turn
        self.task_cards = task_cards
        self.turn_indicator = turn_indicator.TurnIndicator(players[curr_turn])
        self.scoreboard = scoreboard.Scoreboard(task_cards, [], [])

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
    
    def move_player(self, player, index):
        if self.moves == 0 and self.actions > 0:
            self.actions -= 1
            # move the player to the new index
            self.moves += 1
            player.set_position(index)
        elif self.moves > 1 and self.actions == 0:
            raise ValueError("Player has no actions left")
        else :
            # move the player to the new index
            self.moves += 1
            player.set_position(index)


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
    
    def roll_dice(self) -> int:
        self.dice.roll()
        return self.dice.get()
    
    def get_curr_player(self) -> player.Player:
        return self.players[self.curr_turn]
    
    def pick_task(self):
        self.get_curr_player().pick_task(self.task_cards.pop())

    def complete_task(self, task):
        self.get_curr_player().complete_task(task)

    def get_scoreboard(self) -> scoreboard.Scoreboard:
        return self.scoreboard
    
    def get_actions(self) -> int:
        return self.actions

