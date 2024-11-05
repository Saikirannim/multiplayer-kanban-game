from . import socketio, utilities, game_logic, game_instance
from .game_state.game_board import GameBoard
from .constants import *
from flask import request, session, url_for
from flask_socketio import join_room, emit

@socketio.on(ON_ROLL_DICE)
def roll_dice():
    values = GameBoard.roll_dice()

    emit(EMIT_ROLLED_DICE, values)

@socketio.on(ON_MOVE_PLAYER)
def move_player(data):
    GameBoard.move_player(data['player'], data['index'])

    emit(EMIT_PLAYER_MOVED, data)

@socketio.on(ON_PICK_TASK)
def pick_task(data):
    GameBoard.pick_task()

    emit(EMIT_TASK_CARD_PICKED, GameBoard.get_curr_player().get_tasks())

@socketio.on(ON_COMPLETE_TASK)
def complete_task(data):
    GameBoard.complete_task(data['task'])

    emit(EMIT_TASK_CARD_COMPLETED, data)

@socketio.on(ON_END_TURN)
def end_turn():
    GameBoard.end_turn()

    emit(EMIT_PLAYER_TURN, GameBoard.get_curr_player())

@socketio.on(ON_USE_ABILITY)
def use_ability(data):
    pass

@socketio.on(ON_GET_SCOREBOARD)
def get_scoreboard():
    emit(EMIT_SCOREBOARD, GameBoard.get_scoreboard())

@socketio.on(ON_GET_ROUND)
def get_round():
    emit(EMIT_ROUND, GameBoard.get_round())

@socketio.on(ON_GET_PLAYER_ACTIONS)
def get_player_actions():
    emit(EMIT_PLAYER_ACTIONS, GameBoard.get_actions())
