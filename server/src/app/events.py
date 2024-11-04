from . import socketio, utilities, game_logic, game_instance
from .constants import *
from flask import request, session, url_for
from flask_socketio import join_room, emit
import random
import string
from .game_state.dice import Dice

dice = Dice()


@socketio.on(ON_SET_PLAYER_NAME)
def set_player_name(data):
    """
    Set the player name for the session. Game not started yet so no update to the game state.
    :param data: Data from the client containing t  1he game_code and the player name.
    :return:
    """
    print('Setting player name.')
    player_name = data[SESSION_PLAYER_NAME]

    if not player_name:
        utilities.alert_client('Player name not sent!')
        return

    if not utilities.validate_player_name(player_name):
        utilities.alert_client('Invalid player name!')
        return
    

    session[SESSION_PLAYER_NAME] = player_name

    emit(EMIT_PLAYER_NAME_SET, {SESSION_PLAYER_NAME: player_name})


@socketio.on(ON_GET_PALYER_NAME)
def request_player_name():
    player_name = session[SESSION_PLAYER_NAME]

    if not player_name:
        utilities.alert_client('Player name not set!')
        return

    emit(EMIT_PLAYER_NAME, {SESSION_PLAYER_NAME: player_name})


@socketio.on(ON_CREATE_GAME)
def create_game():
    """
    Create a game with a unique game code. When a client requests it.
    """
    game_code = utilities.generate_game_code()

    result = game_logic.create_game(game_code)

    if not result:
        utilities.alert_client('Failed to create game!')
        return

    print(f'Game created with code: {game_code}')

    emit(EMIT_GAME_CREATED, {SESSION_GAME_CODE: game_code})

@socketio.on(ON_JOIN_GAME)
def join_game(data):
    """
    Join a game with the given game code. When a client requests it.

    :param data: Data from the client containing the game code. Contsains the code of the game the client wants to join.
    """
    game_code = data[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]

    if not utilities.verify_game_code(game_code):
        return

    game_instance = game_logic.get_game(game_code)
    print('game_instance: ', game_instance)

    print('players: ', game_instance.players())
    result = game_instance.add_player(player_name)

    if not result:
        print(f'Player {player_name} failed to join game {game_code}')
        utilities.alert_client('Failed to join game!')
        return
    
    session[SESSION_GAME_CODE] = game_code

    print(f'Player {player_name} joined game {game_code}')

    join_room(room=game_code)

    player_names = game_instance.players()

    emit(EMIT_GAME_JOINED, {SESSION_GAME_CODE: game_code}) # Inform the requesting client that they have joined the game.
    emit(EMIT_PLAYER_NAMES, {'player_names': player_names}, room=game_code, broadcast=True) # Broadcast an updated player list to all clients in the game.
    emit(EMIT_CHAT_CLIENT, # Broadcast a message to all clients in the game that a new player has joined.
        {'message': f'{player_name} has joined the game.', 'senderName': 'Server'}, 
        room=game_code, 
        broadcast=True,
        skip_sid=request.sid)

@socketio.on(ON_CHAT_SERVER)
def handle_chat_message(data):
    message = data['message']
    sender_name = data['senderName']
    
    # Broadcast the message to all connected clients
    emit(EMIT_CHAT_CLIENT, {'message': message, 'senderName': sender_name}, broadcast=True)

@socketio.on(ON_DISCONNECT)
def handle_disconnect():
    """
    Handle a client disconnecting from the server.
    """
    print('Client disconnect event triggered.')

    # Required fields not in session data. No need to continue.
    if not utilities.validate_session_data():
        print('Session data not set, disconnect event complete.')
        return
    
    # Session data is valid. Continue with disconnect logic.
    game_code = session[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]

    # Game code not in session data. No need to continue.
    if not game_logic.game_exists(game_code):
        print(f'Game {game_code} does not exist.')
        return
    
    game_instance = game_logic.get_game(game_code)
    
    # Player is not in the game. No need to remove them.
    if not game_instance.has_player(player_name):
        print(f'Player {player_name} is not in game {game_code}')
        return
    
    result = game_instance.remove_player(player_name)

    if not result:
        print(f'Failed to remove player {player_name} from game {game_code}')
        return
    
    print(f'Player {player_name} removed from game {game_code}')

    # Game is empty, delete it.
    if game_logic.game_is_empty(game_code):
        game_logic.delete_game(game_code)
        return
    
    # Game still has players, the disconnect needs to be broadcasted.
    player_names = game_instance.players()

    # Broadcast the updated player list to all clients in the game.
    emit(EMIT_PLAYER_NAMES, {'player_names': player_names}, room=game_code, broadcast=True)

    # Broadcast a chat message to all clients in the game that a player has left.
    emit(EMIT_CHAT_CLIENT, {'message': f'{player_name} has left the game.', 'senderName': 'Server'}, room=game_code, broadcast=True)

@socketio.on(ON_TERMINAL)
def handle_terminal_message(data):
    """
    Handle a message from the development console.
    """

    if not utilities.validate_session_data():
        print('Session data not set, terminal cannot complete.')
        return
    
    game_code = session[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]
    
    command = data['command']
    print(f'Terminal command recieved: {command}')
    response  = f'Terminal command recieved: {command}'

    utilities.send_to_console(response) # for testing purposes

    game_logic.parse_command(game_code, command)

@socketio.on(ON_SET_PLAYER_ROLE)
def set_player_role(data):
    """
    Set the player role for the session. Game not started yet so no update to the game state.
    :param data: Data from the client containing the player role. Expects the dictionary key 'role'.
    :return:
    """
    if not utilities.validate_session_data():
        utilities.alert_client('Session data not set!')
        return
    
    if not utilities.data_has_field(data, ['role']):
        utilities.alert_client('Player role not sent!')
        return
    
    player_name = session[SESSION_PLAYER_NAME]
    game_code = session[SESSION_GAME_CODE]
    role = data['role']

    if not game_logic.player_in_game(player_name, game_code):
        utilities.alert_client('Player not in game!')
        return
    
    game = game_logic.get_game(game_code)
    result = game.assign_role(player_name, role)

    if not result:
        utilities.alert_client('Failed to set player role!')
    
    session[SESSION_PLAYER_ROLE] = role
    print(f'Player role set to {role}')
    emit(EMIT_PLAYER_ROLE_SET, {'role': role})

@socketio.on(ON_GET_PLAYER_ROLE)
def request_player_role():

    if not utilities.validate_session_data():
        utilities.alert_client('Session data not set!')
        return
    
    role = session[SESSION_PLAYER_ROLE]

    emit(EMIT_PLAYER_ROLE, {'role': role})


@socketio.on(ON_SET_PLAYER_READY)
def set_player_ready_status(data):
    """
    Set a player's ready status on request from the client.
    The player must be part of the game to set the ready.
    The update is broadcasted to all clients in the game.
    :param data: Data from the client containing the ready status. Expects the dictionary key 'ready'.

    """

    if not utilities.validate_session_data():
        utilities.alert_client('Session data not set!')
        return
    
    if not utilities.data_has_field(data, ['ready']):
        utilities.alert_client('Ready status not sent!')
        return
    
    ready = data['ready']
    game_code = session[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]

    if not game_logic.player_in_game(player_name, game_code):
        utilities.alert_client('Player not in game!')
        return
    
    game = game_logic.get_game(game_code)

    result = game.set_player_ready(player_name, ready)

    if not result:
        utilities.alert_client('Failed to set player ready status!')
        return
    
    emit(EMIT_PLAYER_READY_CHANGED, {'ready': ready, 'player_name': player_name}, room=game_code, broadcast=True)

@socketio.on(ON_ALL_PLAYERS_READY)   
def request_all_player_ready():

    game_code = session[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]

    if not utilities.validate_session_data():
        utilities.alert_client('Session data not set!')
        return

    if not game_logic.player_in_game(player_name, game_code):
        utilities.alert_client('Player not in game!')
        return
    
    game = game_logic.get_game(game_code)
    result = game.all_players_ready()
    
    emit(EMIT_ALL_PLAYERS_READY, {'ready': result}, room=game_code, broadcast=True)

@socketio.on(ON_ROLL_DICE)
def handle_roll_dice():
    """
    Handle a client request to roll the dice.
    """
    if not utilities.validate_session_data():
        utilities.alert_client('Session data not set')
        return
    
    game_code = session[SESSION_GAME_CODE]
    player_name = session[SESSION_PLAYER_NAME]

    if not game_logic.player_in_game(player_name, game_code):
        utilities.alert_client('Player not in game')
        return
    
    dice.roll()
    result = dice.get()

    emit(EMIT_DICE_ROLLED, {'dice': result, 'player_name': player_name}, room=game_code, broadcast=True)