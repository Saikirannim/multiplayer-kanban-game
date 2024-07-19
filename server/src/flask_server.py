from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import os

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)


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
    app.run(host='0.0.0.0', port=port, debug=False)


@app.route('/')
def main_page():
    """
    Load the main page of the website.
    """
    return render_template('index.html', message='Hello, World!')


@app.route('/new_game')
def new_game_page():
    """
    Load the new game page of the website.
    """
    return render_template('simple_game.html', position=position)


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


# Used for testing the server locally.
if __name__ == '__main__':
    app.run(debug=True)
