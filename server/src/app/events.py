from . import socketio, utilities, game_logic
from .constants import *
from flask import request, session, url_for
from flask_socketio import join_room, emit
import random
import string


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
    # Create a random game code.
    game_code = utilities.generate_game_code()

    result = game_logic.create_game(game_code)

    if not result:
        utilities.alert_client('Failed to create game!')
        return

    print(f'Game created with code: {game_code}')

    emit(EMIT_GAME_CREATED, {SESSION_GAME_CODE: game_code})

@socketio.on(ON_JOIN_GAME)
def join_game(data):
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

    print(f'Player {player_name} joined game {game_code}')

    join_room(room=game_code)

    emit(EMIT_GAME_JOINED, {SESSION_GAME_CODE: game_code})
    emit(EMIT_PLAYER_NAMES, {SESSION_GAME_CODE: game_code}, room=game_code, broadcast=True)

@socketio.on(ON_CHAT_SERVER)
def handle_chat_message(data):
    message = data['message']
    sender_name = data['senderName']
    
    # Broadcast the message to all connected clients
    emit(EMIT_CHAT_CLIENT, {'message': message, 'senderName': sender_name}, broadcast=True)


    