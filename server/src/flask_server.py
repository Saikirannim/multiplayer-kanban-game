from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def main_page():
    return render_template('index.html', message='Hello, World!')


@app.route('/new_game')
def new_game_page():
    return render_template('new_game.html')


@app.route('/about')
def about_page():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True)
