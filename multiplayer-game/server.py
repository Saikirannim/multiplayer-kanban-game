from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

players = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print(f'A player connected: {request.sid}')
    players[request.sid] = {'x': 100, 'y': 100}
    emit('currentPlayers', players)
    emit('newPlayer', {'id': request.sid, 'x': 100, 'y': 100}, broadcast=True)

@socketio.on('move')
def handle_move(data):
    players[request.sid] = {'x': data['x'], 'y': data['y']}
    emit('playerMoved', {'id': request.sid, 'x': data['x'], 'y': data['y']}, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    del players[request.sid]
    emit('playerDisconnected', request.sid, broadcast=True)

if __name__ == '__main__':
    try:
        socketio.run(app, host='0.0.0.0', port=5001, debug=True)
        print("Starting Flask server...")

    except Exception as e:
        print(f"Error occurred: {e}")


