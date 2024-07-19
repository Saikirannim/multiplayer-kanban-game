from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_socketio import SocketIO, join_room, emit
import random
import string
import os

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

# Dictionary to hold game rooms and their states
games = {}

# Initial position of the box
position = {'x': 50, 'y': 50}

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


@app.route('/new_game', methods=['POST'])
def new_game():
    game_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    games[game_code] = {'players': []}
    return redirect(url_for('game', code=game_code))


@app.route('/join_game', methods=['POST'])
def join_game():
    game_code = request.form['game_code'].upper()
    if game_code in games:
        return redirect(url_for('game', code=game_code))
    return 'Game not found', 404


@socketio.on('join')
def on_join(data):
    room = data['room']
    join_room(room)
    games[room]['players'].append(request.sid)
    emit('player_joined', {'num_players': len(games[room]['players'])}, room=room)


@socketio.on('move')
def on_move(data):
    room = data['room']
    # Here would be your movement logic
    emit('update_position', data, room=room)


@app.route('/game/<code>')
def game(code):
    return render_template('simple_game.html', game_code=code)


@app.route('/about')
def about_page():
    """
    Load the about page of the website.
    """
    return render_template('about.html')


@app.route('/move', methods=['POST'])
def move():
    direction = request.json['direction']
    if direction == 'up':
        position['y'] -= 10
    elif direction == 'down':
        position['y'] += 10
    elif direction == 'left':
        position['x'] -= 10
    elif direction == 'right':
        position['x'] += 10
    # Keep the box within bounds
    position['x'] = max(0, min(position['x'], 290))
    position['y'] = max(0, min(position['y'], 290))
    return jsonify(position)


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
