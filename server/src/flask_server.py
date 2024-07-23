from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from flask_socketio import SocketIO, join_room, emit
import random
import string
import os

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, ping_interval=10, ping_timeout=5)

# Dictionary to hold game rooms and their states
games = {}

# Initial position of the box
# position = {'x': 50, 'y': 50}

players = {
    'player1': {'x': 50, 'y': 50},
    'player2': {'x': 250, 'y': 250}
}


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
    """
    return render_template('index.html', message='Hello, World!')


@socketio.on('create_lobby')
def on_create_lobby():
    """
    When the first player starts a new game, they join the lobby waiting for a second player to join.
    A random and the game state is initialized and stored in the 'games' dictionary.
    The player is added to the room and their 'id' is stored to differentiate between players in the room.
    The player is then sent the lobby page with the game_code as a URL parameter until the second player joins.
    """
    print('Request to create lobby')
    game_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5)).strip().upper()
    # join_room(game_code)

    # session['game_code'] = game_code

    first_player_id = request.sid
    join_room(first_player_id)
    players_in_game = {first_player_id: 'player1'}

    games[game_code] = {'players': players_in_game, 'game_code': game_code}
    #list_room_members(game_code)

    emit('redirect', {'url': url_for('lobby', game_code=game_code)})


def can_join(game_code) -> bool:
    """
    Check if a player can join a game.
    :param game_code: The game code to check.
    :return: True if the player can join, False otherwise.
    """
    print('Game code exists: ', game_code in games)
    print('Number of players: ', len(games[game_code]['players']))
    print(games[game_code]['players'])
    return game_code in games and len(games[game_code]['players']) < 2


@socketio.on('join_lobby')
def on_join_lobby(data):
    """
    When the second player joins the lobby, they are added to the room and their 'id' is stored to differentiate.
    :param data: Data from the client containing the game_code.
    :return:
    """
    game_code = data['game_code'].strip().upper()
    print('Game code:', game_code, 'Type:', type(game_code))

    print('Request to join lobby ', game_code)

    if can_join(game_code):
        print('Joining lobby')
        print('keys: ', games[game_code]['players'].keys())
        print('id: ', request.sid)

        second_player_id = request.sid
        print('Before join:')
        #list_room_members(game_code)
        join_room(second_player_id)

        # session['game_code'] = game_code

        games[game_code]['players'][second_player_id] = 'player2'

        # Notify all members of the room that the second player has joined that the game is starting and serve the
        # game page.
        # print(games)
        # print(session)
        list_room_members(game_code)
        #emit('redirect', {'url': url_for('game', game_code=game_code)}, to=game_code, broadcast=True)
        send_to_all_players(game_code, 'redirect', {'url': url_for('game', game_code=game_code)})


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


@socketio.on('create_game')
def on_create_game():
    """
    Create a new game as a result of a user request originating from the client index page.
    Creates a random game code and stores the game state in the 'games' dictionary.
    Creates a new player to represent the user who created the game.
    Given that the game is being created, the player is assigned the role of 'player1'.
    :return: The game.html page with the game_code as a URL parameter.
    """
    player = 'player1'
    game_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    room = game_code
    # games[game_code] = {'players': [player], 'game_code': game_code}
    # session['game_code'] = game_code
    # emit('game_created', {'game_code': game_code}, room=request.sid) # New event kind of necessary.
    # return redirect(url_for('simple_game', game_code=game_code, player='player1'))
    # return render_template('game.html', game_code=game_code, player=player)


@socketio.on('join_game')
def on_join_game(data):
    """
    Join an existing game as a result of a user request originating from the client index page.
    The user must provide the game code to join the game.
    Since the game is ongoing, the player is assigned the role of 'player2'.
    :param data: The data object containing the game_code.
    :return:
    """
    return
    game_code = data['game_code'].upper()
    if game_code in games and len(games[game_code]['players']) < 2:
        join_room(game_code)
        player = 'player2'
        player_id = request.sid
        games[game_code]['players'].append(player)
        emit('game_joined', {'role': player}, room=player_id)
        emit('player_joined', {'num_players': len(games[game_code]['players'])}, room=game_code)
    else:
        emit('error', {'message': 'Game is full or does not exist.'}, room=request.sid)


# @socketio.on('join')
# def on_join(data):
#     room = data['room']
#     join_room(room)
#     games[room]['players'].append(request.sid)
#     emit('player_joined', {'num_players': len(games[room]['players'])}, room=room)


# @socketio.on('move')
# def on_move(data):
#     room = data['room']
#     # Here would be your movement logic
#     emit('update_position', data, room=room)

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
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)
