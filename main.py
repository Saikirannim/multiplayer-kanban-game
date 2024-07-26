from server.src import create_app, socketio
import os

app = create_app(debug=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 80))
    socketio.run(app, host='0.0.0.0', port=port, debug=False, allow_unsafe_werkzeug=True)


