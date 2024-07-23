from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from flask_socketio import SocketIO, join_room, emit
import random
import string
import os

USER_ID_TAG = 'user_id'
MAX_PLAYERS = 2

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, ping_interval=10, ping_timeout=5)

# Dictionary to hold game rooms and their states
games = {}

# Dictionary to hold the room code and the request ids of the players in the room.
room_code_to_request_ids = {'default': []}

players = {
    'player1': {'x': 50, 'y': 50},
    'player2': {'x': 250, 'y': 250}
}


@socketio.on('reapply_membership')
def reapply_room_membership():
    """
    Reapply the room membership of all players in the games dictionary.
    When pages are reloaded or new pages served, users session ids will change.
    This method is called to reapply the room membership to the new request id.
    :return:
    """
    user_id = session[USER_ID_TAG]
    request_id = request.sid

    for room_code, user_id_list in room_code_to_request_ids.items():
        if user_id in user_id_list:
            join_room(room=room_code, sid=request_id)


def start():
    """
    Start the Flask server in PRODUCTION mode. Called the main.py in the root directory.
    Should not be used for localhost testing (Use the main method at the end of this file).
    """
    port = int(os.environ.get('PORT', 80))
    socketio.run(app, host='0.0.0.0', port=port, debug=False, allow_unsafe_werkzeug=True)


@app.route('/')
def main_page():
    """
    Load the main page of the website.
    Establishes a session for the user so that a persistent websocket connection can be maintained.
    """
    if USER_ID_TAG not in session:
        session[USER_ID_TAG] = os.urandom(16).hex()

    return render_template('index.html', message='Hello, World!')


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


@socketio.on('create_lobby')
def on_create_lobby():
    """
    When the first player starts a new game, they join the lobby waiting for a second player to join.
    A random and the game state is initialized and stored in the 'games' dictionary.
    The player is added to the room and their 'id' is stored to differentiate between players in the room.
    The player is then sent the lobby page with the game_code as a URL parameter until the second player joins.
    """
    game_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5)).strip().upper()

    first_player_id = get_session_user_id()
    request_id = request.sid

    # Update the server state to store the game code and the request id of the player.
    update_connection_state(request_id, game_code, first_player_id)

    # Update the game state to store the game code and the player id.
    players_in_game = {first_player_id: 'player1'}
    games[game_code] = {'players': players_in_game, 'game_code': game_code}

    # Notify the player that the game has been created, and they are waiting for a second player.
    emit('redirect', {'url': url_for('lobby', game_code=game_code)})


def can_join(game_code) -> bool:
    """
    Check if a player can join a game.
    :param game_code: The game code to check.
    :return: True if the player can join, False otherwise.
    """
    return game_code in games and len(games[game_code]['players']) < 2


@socketio.on('join_lobby')
def on_join_lobby(data):
    """
    When the second player joins the lobby, they are added to the room and their 'id' is stored to differentiate.
    :param data: Data from the client containing the game_code.
    :return:
    """
    game_code = data['game_code'].strip().upper()

    if can_join(game_code):
        second_player_id = get_session_user_id()
        request_id = request.sid

        players_in_game = len(games[game_code]['players'])

        # Check if the game is full, notify the player and do not allow them to join.
        if players_in_game == MAX_PLAYERS:
            emit('alert', {'message': 'Game is full!'})
            return

        update_connection_state(request_id, game_code, second_player_id)

        games[game_code]['players'][second_player_id] = f'player{players_in_game + 1}'

        print(games[game_code]['players'])

        # Send the lobby to the second player.
        emit('redirect', {'url': url_for('lobby', game_code=game_code)})
        # Notify all players of the current number of players in the game.
        emit('update_players', {'count': len(games[game_code]['players'])}, to=game_code, broadcast=True)


def send_to_all_players(game_code, event, data):
    """
    Send a message to all players in a game.
    :param game_code: The code to identify the game.
    :param event: The event to send through the socket.
    :param data: Any data to be sent with the event. (e.g. {'url': url_for('game', game_code=game_code)})
    :return:
    """
    game_from_code = games[game_code]

    if game_from_code:
        for player_id in game_from_code['players'].keys():
            print(f"Sending {event} to {player_id}")
            list_room_members(player_id)
            emit(event, data, to=player_id)


def list_room_members(room):
    # If using the internal method (not recommended for production)
    namespace = '/'  # Default namespace
    try:
        members = socketio.server.manager.rooms[namespace][room]
        print(f"Current members in room {room}: {list(members.keys())}")
    except KeyError:
        print(f"No such room {room} exists or it is empty.")


@socketio.on('id_check')
def id_check():
    print(f"Current session id: {request.sid}")


@app.route('/lobby/<game_code>')
def lobby(game_code):
    """
    Load the lobby page of the website.
    """
    return render_template('lobby.html', game_code=game_code)


@app.route('/game/<game_code>')
def game(game_code):
    """
    Load the game page of the website.
    """
    return render_template('game.html', game_code=game_code)


@socketio.on('start_game')
def start_game(data):
    if 'game_code' not in data or data['game_code'] not in games:
        emit('alert', {'message': 'Game code not found!'})
        return

    game_code = data['game_code']
    current_game = games[game_code]

    if len(current_game['players']) < 2:
        emit('alert', {'message': 'Not enough players to start the game!'})
        return

    # Game exists and has the correct number of players.
    emit('redirect', {'url': url_for('game', game_code=game_code)}, to=game_code, broadcast=True)


@socketio.on('move')
def on_move(data):
    game_code = session.get('game_code')
    player_id = request.sid
    direction = data['direction']
    if game_code and player_id in games[game_code]['players']:
        role = games[game_code]['players'][player_id]
        emit('update_position', {'role': role, 'direction': direction}, room=game_code)


@app.route('/about')
def about_page():
    """
    Load the about page of the website.
    """
    return render_template('about.html')


# @app.route('/move', methods=['POST'])
# def move():
#     direction = request.json['direction']
#     if direction == 'up':
#         position['y'] -= 10
#     elif direction == 'down':
#         position['y'] += 10
#     elif direction == 'left':
#         position['x'] -= 10
#     elif direction == 'right':
#         position['x'] += 10
#     # Keep the box within bounds
#     position['x'] = max(0, min(position['x'], 290))
#     position['y'] = max(0, min(position['y'], 290))
#     return jsonify(position)


@socketio.on('move')
def handle_move(data):
    player = data['player']
    direction = data['direction']
    if player in players:
        if direction == 'up':
            players[player]['y'] -= 10
        elif direction == 'down':
            players[player]['y'] += 10
        elif direction == 'left':
            players[player]['x'] -= 10
        elif direction == 'right':
            players[player]['x'] += 10

        # Check for win condition
        if players['player1']['x'] == players['player2']['x'] and players['player1']['y'] == players['player2']['y']:
            emit('game_over', {'winner': player}, broadcast=True)
        else:
            emit('update_position', {player: players[player]}, broadcast=True)


# Used for testing the server locally.
if __name__ == '__main__':
    # NOTE: When run locally, use two different browsers to test the game.
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)
