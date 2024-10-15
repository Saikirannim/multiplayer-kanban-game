from flask import Flask
from flask_socketio import SocketIO
import os

socketio = SocketIO()


def create_app(debug=False):
    """Create an application."""

    # Get the absolute path to the folder where app.py is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Construct the full path to the server/src/templates directory
    template_dir = os.path.join(current_dir, '..', 'templates')
    static_dir = os.path.join(current_dir, '..', 'build')
    
    # Initialize the Flask app, specifying the templates folder
    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

    app.debug = debug
    app.config['SECRET_KEY'] = 'your_secret_key'


    from .routes import main as main_blueprint
    app.register_blueprint(main_blueprint)

    socketio.init_app(app, ping_interval=10, ping_timeout=5)

    from . import events
    from . import game_events

    return app
