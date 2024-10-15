from . import socketio, utilities, game_logic, game_instance
from game_state.game_board import GameBoard
from .constants import *
from flask import request, session, url_for
from flask_socketio import join_room, emit
import random
import string

@socketio.on(ON_ROLL_DICE)
def roll_dice():
    pass

@socketio.on(ON_MOVE_PLAYER)
def move_player(data):
    GameBoard.move_player(data['player'], data['index'])

    emit(EMIT_PLAYER_MOVED, data)

@socketio.on(ON_PICK_TASK)
def pick_task(data):
    pass

@socketio.on(ON_COMPLETE_TASK)
def complete_task(data):
    pass

@socketio.on(ON_END_TURN)
def end_turn():
    pass

@socketio.on(ON_USE_ABILITY)
def use_ability(data):
    pass
