from flask import Blueprint, render_template, session
import os

main = Blueprint('main', __name__)
USER_ID_TAG = 'user_id'


@main.route('/')
def main_page():
    import os
    print("Current working directory:", os.getcwd())

    """
    Load the main page of the website.
    Establishes a session for the user so that a persistent websocket connection can be maintained.
    """
    if USER_ID_TAG not in session:
        session[USER_ID_TAG] = os.urandom(16).hex()

    return render_template('index.html', message='Hello, World!')


@main.route('/lobby/<game_code>')
def lobby(game_code):
    """
    Load the lobby page of the website.
    """
    return render_template('lobby.html', game_code=game_code)


@main.route('/game/<game_code>')
def game(game_code):
    """
    Load the game page of the website.
    """
    return render_template('game.html', game_code=game_code)


@main.route('/about')
def about_page():
    """
    Load the about page of the website.
    """
    return render_template('about.html')
