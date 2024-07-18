from flask import Flask, render_template
import os

app = Flask(__name__)


def start():
    """
    Start the Flask server in PRODUCTION mode. Called the main.py in the root directory.
    Should not be used for localhost testing (Use the main method at the end of this file).
    """
    port = int(os.environ.get('PORT', 80))
    app.run(host='0.0.0.0', port=port, debug=False)


@app.route('/')
def main_page():
    return render_template('index.html', message='Hello, World!')


@app.route('/new_game')
def new_game_page():
    return render_template('new_game.html')


@app.route('/about')
def about_page():
    return render_template('about.html')


# Used for testing the server locally.
if __name__ == '__main__':
    app.run(debug=True)
