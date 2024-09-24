from flask import session
from flask_socketio import join_room, emit
import os
from . import game_logic
from . import socketio

USER_ID_TAG = 'user_id'

SESSION_USERNAME = 'username'
SESSION_GAME_CODE = 'game_code'

# Dictionary to hold the room code and the request ids of the players in the room.
room_code_to_request_ids = {'default': []}


def update_connection_state(request_id, game_code, user_id):
    """
    Update the connection state of the player.
    Associate the player's request id with the game code (room).
    :param request_id: The request id of the player used to identify their requests.
    :param game_code: The game in which the player is participating. Represents the room.
    :param user_id: The user id of the player. Attached to the session and may be associated with multiple request ids.
    :return:
    """

    if not room_code_to_request_ids.get(game_code):
        room_code_to_request_ids[game_code] = [user_id]
    else:
        room_code_to_request_ids[game_code].append(user_id)

    join_room(room=game_code, sid=request_id)


def get_session_user_id():
    """
    Create a session for the user with a unique user id if it does not already exist.
    :return: The user id of the player.
    """
    if USER_ID_TAG not in session:
        session[USER_ID_TAG] = os.urandom(16).hex()

    return session[USER_ID_TAG]


def list_room_members(room):
    # If using the internal method (not recommended for production)
    namespace = '/'  # Default namespace
    try:
        members = socketio.server.manager.rooms[namespace][room]
        print(f"Current members in room {room}: {list(members.keys())}")
    except KeyError:
        print(f"No such room {room} exists or it is empty.")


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
    Validate the session data.
    Check if the player's name and game code are set.
    :return: True if the session data is valid, False otherwise.
    """
    if not session.get(SESSION_USERNAME):
        print('Player name not set in session.')
        return False

    if not session.get(SESSION_GAME_CODE):
        print('Game code not set in session.')
        return False

    return True