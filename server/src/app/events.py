from . import socketio, utilities, game_logic
from flask import request, session, url_for
from flask_socketio import join_room, emit
import random
import string


@socketio.on('reapply_membership')
def reapply_room_membership():
    """
    Reapply the room membership of all players in the games dictionary.
    When pages are reloaded or new pages served, users session ids will change.
    This method is called to reapply the room membership to the new request id.
    :return:
    """
    user_id = session[utilities.USER_ID_TAG]
    request_id = request.sid

    for room_code, user_id_list in utilities.room_code_to_request_ids.items():
        if user_id in user_id_list:
            join_room(room=room_code, sid=request_id)


@socketio.on('create_lobby')
def on_create_lobby():
    """
    When the first player starts a new game, they join the lobby waiting for a second player to join.
    A random and the game state is initialized and stored in the 'games' dictionary.
    The player is added to the room and their 'id' is stored to differentiate between players in the room.
    The player is then sent the lobby page with the game_code as a URL parameter until the second player joins.
    """
    game_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5)).strip().upper()

    first_player_id = utilities.get_session_user_id()
    request_id = request.sid

    print('Request to create lobby received.')

    # Update the server state to store the game code and the request id of the player.
    utilities.update_connection_state(request_id, game_code, first_player_id)

    # Update the game state to store the game code and the player id and player name.
    game_logic.add_player_to_game(first_player_id, 'player1', game_code)

    # Notify the player that the game has been created, and they are waiting for additional player(s).
    emit('redirect', {'url': url_for('main.lobby', game_code=game_code)})

@socketio.on('request_set_player_name')
def set_player_name(data):
    """
    Set the player name for the session. Game not started yet so no update to the game state.
    :param data: Data from the client containing t  1he game_code and the player name.
    :return:
    """
    print('Setting player name.')
    player_name = data['player_name']

    if not utilities.validate_player_name(player_name):
        return

    session['player_name'] = player_name

    emit('confirm_player_name', {'player_name': player_name, 'is_valid': True})

    # utilities.alert_client(f'Player name set to {player_name}.')
    # print('Player name set to', session['player_name'])


@socketio.on('join_lobby')
def on_join_lobby(data):
    """
    When the second player joins the lobby, they are added to the room and their 'id' is stored to differentiate.
    :param data: Data from the client containing the game_code.
    :return:
    """
    game_code = data['game_code'].strip().upper()

    if not game_logic.can_join(game_code):
        utilities.alert_client('Game does not exist or is full!')
        return

    # Player can join the game.
    second_player_id = utilities.get_session_user_id()
    request_id = request.sid

    players_in_game = game_logic.get_number_of_players(game_code)

    # Add the player to the room.
    utilities.update_connection_state(request_id, game_code, second_player_id)

    # Update the game state to store new player.
    new_player_name = f'player{players_in_game + 1}'
    game_logic.add_player_to_game(second_player_id, new_player_name, game_code)

    # Send the lobby to the second player.
    emit('redirect', {'url': url_for('main.lobby', game_code=game_code)})

    # Notify all players in the lobby of the current number of players in the game.
    utilities.broadcast_player_count(game_code)


@socketio.on('start_game')
def start_game(data):
    # Check if the game code was sent.
    if 'game_code' not in data:
        utilities.alert_client('Game code not sent!')
        return

    game_code = data['game_code']

    # Check if the game exists.
    if not game_logic.game_exists(game_code):
        utilities.alert_client('Game does not exist!')
        return

    if not game_logic.game_is_full(game_code):
        players_in_lobby = game_logic.get_number_of_players(game_code)
        utilities.alert_client(f'Game is not full! Players in lobby: {players_in_lobby}')
        return

    # Game exists and has the correct number of players. Serve the game page (via redirect).
    emit('redirect', {'url': url_for('main.game', game_code=game_code)}, to=game_code, broadcast=True)


@socketio.on('id_check')
def id_check():
    print(f"Current session id: {request.sid}")


@socketio.on('request_player_count')
def request_player_count(data):
    game_code = data['game_code']

    if not utilities.verify_game_code(game_code):
        return

    utilities.broadcast_player_count(game_code)

@socketio.on('request_player_name')
def request_player_name():
    player_name = session['player_name']

    emit('return_player_name', {'player_name': player_name})
