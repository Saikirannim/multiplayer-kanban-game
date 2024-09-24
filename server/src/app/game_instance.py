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
    
    def parse_command(self, game_code, message):
        message_parts = message.split(' ')
        command = message_parts[0]
        # create game instance
        cards = []
        for i in range(1, 20):
            card = TaskCard('task' + str(i), 'description' + str(i))
            cards.append(card)
        # create the game board
        col, row = (6, 6)
        board =[[1]*col]*row
        game = GameBoard(board, self.player_names, 0, cards)
        # commands: move, pick, complete
        if command == 'move':
            # move player to a new position
            distance = int(message_parts[1])
            game.move_player(self.player_names[0], distance)
        elif command == 'pick':
            # pick a task card
            choice = str(message_parts[1])
            for i in range(len(cards)):
                if cards[i].getname() == choice:
                    task = cards.pop(i)
                    task.assign_task(self.player_names[0])
                else:
                    return 'Invalid task card choice'
        elif command == 'complete':
            # complete a task card
            choice = str(message_parts[1])
            for i in range(len(self.player_names[0].get_tasks())):
                if self.player_names[0].get_tasks()[i].getname() == choice:
                    task = self.player_names[0].get_tasks().pop(i)
                    task.complete_task(self.player_names[0])
                else:
                    return 'Invalid task card choice'
        else:
            return 'Invalid command'
        