import config

# Dictionary to hold game rooms and their states
games = {}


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


def get_number_of_players(game_code):
    """
    Get the number of players in a game.
    :param game_code: The game code to check.
    :return: The number of players in the game.
    """
    return len(games[game_code]['players'])


def game_is_full(game_code):
    """
    Check if a game is full.
    :param game_code: The game code to check.
    :return: True if the game is full, False otherwise.
    """
    return get_number_of_players(game_code) == config.Config.MAX_PLAYERS
