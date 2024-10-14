from flask import session
from flask_socketio import join_room, emit
import os
from . import game_logic
from . import socketio
from .constants import *


def alert_client(message):
    print(f'Alerting client: {message}')
    emit('alert', {'message': message})


def broadcast_player_count(game_code):
    player_count = game_logic.get_number_of_players(game_code)
    emit('update_players', {'count': player_count}, to=game_code, broadcast=True)


def verify_game_code(game_code) -> bool:
    """
    Verify that the game code is valid. If not, alert the client.
    :param game_code: The game code to verify.
    :return: True if the game code is valid, False otherwise.
    """
    if not game_code:
        alert_client('Game code not sent!')
        return False

    if not game_logic.game_exists(game_code):
        alert_client('Game does not exist!')
        return False

    return True


def validate_player_name(potential_player_name) -> bool:
    """
    Validate the player's name.
    Check for names that are too large or contain invalid characters.
    Possible future implementation: check for profanity.
    :return: True if the player's name is valid, False otherwise.
    """
    if not potential_player_name:
        alert_client('Player name not sent!')
        return False
    
    if len(potential_player_name) > 20:
        alert_client('Player name is too long!')
        return False
    
    return True

def generate_game_code():
    """
    Generate a random 6-digit game code.
    :return: A game code.
    """
    return os.urandom(3).hex().upper()

def validate_session_data():
    """
    Validate the session data. A player name and game_code are required for most operations.
    Check if the player's name and game code are set.
    :return: True if the session data is valid, False otherwise.
    """
    if not session.get(SESSION_PLAYER_NAME):
        print('Player name not set in session.')
        return False

    if not session.get(SESSION_GAME_CODE):
        print('Game code not set in session.')
        return False

    return True

def session_has_role():
    """
    Check if the player's role is set in the session data.
    :return: True if the player's role is set, False otherwise.
    """
    return session.get(SESSION_PLAYER_ROLE) is not None


def send_to_console(message, broadcast=False):
    """
    Send a message to the console.
    :param message: The message to send.
    :param broadcast: If True, send the message to all clients in the game.
    """
    emit(EMIT_TERMINAL, {'message': message}, broadcast=broadcast)


def data_has_field(data: dict, fields: list) -> bool:
    """
    Check if the data dictionary has the required fields.
    :param data: The data dictionary to check.
    :param fields: The fields to check for.
    :return: True if the data dictionary has the required fields, False otherwise.
    """
    for field in fields:
        if field not in data:
            return False
    return True