import config
from server.src.app.game_state.game_board import GameBoard
from server.src.app.game_state.task_card import TaskCard
from . import game_instance

# Dictionary to hold game rooms and their states.
# Maps game code strings to a game_instance object.
games = {}

def game_exists(game_code) -> bool:
    """
    Check if a game exists.
    :param game_code: The game code to check.
    :return: True if the game exists, False otherwise.
    """
    return game_code in games

def get_game(game_code):
    """
    Get the game instance for a game. Use in conjunction with game_exists.
    :param game_code: The game code to get the game instance for.
    :return: The game instance if present, None otherwise.
    """
    if game_code not in games:
        return None
    
    return games[game_code]

def create_game(game_code) -> bool:
    """
    Create a new game instance.
    :param game_code: The game code to create the game instance for.
    :return: True if the game was created, False otherwise.
    """
    if game_exists(game_code):
        return False

    games[game_code] = game_instance.GameInstance(game_code)

    return True



def add_player_to_game(player_id, player_name, game_code):
    """
    Add a player to the game.
    """
    # Update the game state to store the game code and the player id.
    player_to_add = {player_id: player_name}

    if game_code in games:
        games[game_code]['players'].update(player_to_add)
    else:
        games[game_code] = {'players': player_to_add, 'game_code': game_code}


def can_join(game_code) -> bool:
    """
    Check if a player can join a game.
    :param game_code: The game code to check.
    :return: True if the player can join, False otherwise.
    """
    return game_exists(game_code) and len(games[game_code]['players']) < config.Config.MAX_PLAYERS


def game_exists(game_code):
    """
    Check if a game exists.
    :param game_code: The game code to check.
    :return: True if the game exists, False otherwise.
    """
    return game_code in games

def game_is_empty(game_code):
    """
    Check if a game is empty.
    :param game_code: The game code to check.
    :return: True if the game is empty, False otherwise.
    """
    return get_number_of_players(game_code) == 0


def get_number_of_players(game_code):
    """
    Get the number of players in a game.
    :param game_code: The game code to check.
    :return: The number of players in the game.
    """
    return games[game_code].player_count()


def game_is_full(game_code):
    """
    Check if a game is full.
    :param game_code: The game code to check.
    :return: True if the game is full, False otherwise.
    """
    return get_number_of_players(game_code) == config.Config.MAX_PLAYERS

def delete_game(game_code):
    """
    Delete a game.
    :param game_code: The game code to delete.
    """
    if game_exists(game_code):
        print(f'Deleting game {game_code}')
        del games[game_code]
        return
    
    print(f'Game {game_code} does not exist, cannot delete.')

def player_in_game(player_name, game_code) -> bool:
    """
    Check if a game exists and a player is in it.
    :param player_name: The player name to check.
    :param game_code: The game code to check.
    :return: True if the player is in the game, False otherwise.
    """
    if not game_exists(game_code):
        return False
    
    return games[game_code].has_player(player_name)

def parse_command(game_code, message):
    message_parts = message.split(' ')
    command = message_parts[0]
    game = games[game_code]
    # create game instance
    cards = []
    for i in range(1, 20):
        card = TaskCard('task' + str(i), 'description' + str(i))
        cards.append(card)
    # create the game board
    col, row = (6, 6)
    board =[[1]*col]*row
    game = GameBoard(board, game.players(), 0, cards)
    # commands: move, pick, complete
    if command == 'move':
        # move player to a new position
        distance = int(message_parts[1])
        game.move_player(games[game_code].players()[0], distance)
    elif command == 'pick':
        # pick a task card
        choice = str(message_parts[1])
        for i in range(len(cards)):
            if cards[i].getname() == choice:
                task = cards.pop(i)
                task.assign_task(games[game_code].players()[0])
            else:
                return 'Invalid task card choice'
    elif command == 'complete':
        # complete a task card
        choice = str(message_parts[1])
        for i in range(len(games[game_code].players()[0].get_tasks())):
            if games[game_code].players()[0].get_tasks()[i].getname() == choice:
                task = games[game_code].players()[0].get_tasks().pop(i)
                task.complete_task(games[game_code].players()[0])
            else:
                return 'Invalid task card choice'
    else:
        return 'Invalid command'
        
