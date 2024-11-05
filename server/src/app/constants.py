MAX_PLAYERS = 4

# Constants associated with maintaining a client's session data (username ect).
SESSION_PLAYER_NAME = 'player_name'
SESSION_GAME_CODE = 'game_code'
SESSION_PLAYER_ROLE = 'player_role'

# Socket IO emit event names.
EMIT_ALERT = 'alert'                                        # Alert the client with a message.
EMIT_ERROR = 'error'                                        # Alert the client with an error message.
EMIT_GAME_STARTED = 'game_started'                          # Notify all players that the game has started.
EMIT_PLAYER_NAMES = 'player_names'                          # Send a client the players in an exiting game.
EMIT_PLAYER_NAME_SET = 'player_name_set'                    # Notify the client that the player name has been set.
EMIT_PLAYER_NAME = 'player_name'                            # Send the client their player name.
EMIT_GAME_CREATED = 'game_created'                          # Notify the client that a game has been created.
EMIT_GAME_JOINED = 'game_joined'                            # Notify the client that they have joined a game.
EMIT_CHAT_CLIENT = 'chat_client'                            # Send a chat message to the client.
EMIT_TERMINAL = 'terminal_server'                           # Send a message to the terminal of a client.
EMIT_PLAYER_ROLE_SET = 'player_role_set'                    # Notify the client that their player role has been set.
EMIT_PLAYER_ROLE = 'player_role'                            # <role> Send the client their player role.
EMIT_PLAYER_READY_CHANGED = 'player_ready_changed'          # Notify the client that their ready status has been changed.
EMIT_ALL_PLAYERS_READY = 'players_ready'                    # Notify the client if all players are ready or not.

# Constants associated with the game state.
EMIT_TASK_CARD_COMPLETED = 'task_card_completed'            # Notify all clients that a task card has been completed.
EMIT_TASK_CARD_PICKED = 'task_card_picked'                  # Notify all clients that a task card has been picked up.
EMIT_ROLLED_DICE = 'rolled_dice'                            # Notify all clients that the dice has been rolled.
EMIT_PLAYER_MOVED = 'player_moved'                          # Notify all clients that a player has moved.
EMIT_PLAYER_TURN = 'player_turn'                            # Notify all clients that it is a player's turn.
EMIT_SCOREBOARD = 'scoreboard'                              # Send the client the current scoreboard.
EMIT_ROUND = 'round'                                        # Notify all clients of the current round.
EMIT_PLAYER_ACTIONS = 'player_actions'                      # Notify all clients of the current player's actions.


# Socket IO on event names.
ON_CREATE_GAME = 'create_game'                              # Client requests to create a new game.
ON_JOIN_GAME = 'join_game'                                  # Client requests to join an existing game.
ON_START_GAME = 'start_game'                                # Client requests to start a game where all players (should) have joined.
ON_GET_PLAYER_NAMES = 'get_player_names'                    # Client requests the players in an game existing game.
ON_SET_PLAYER_NAME = 'set_player_name'                      # Client requests to set their player name.
ON_GET_PALYER_NAME = 'get_player_name'                      # Client requests their player name.
ON_CHAT_SERVER = 'chat_server'                              # Client sends a chat message to the server.
ON_DISCONNECT = 'disconnect'                                # Client disconnects from the server.
ON_TERMINAL = 'terminal_client'                             # Client sends a message from the development console.
ON_SET_PLAYER_ROLE = 'set_player_role'                      # <role> Client requests to set their player role. 
ON_GET_PLAYER_ROLE = 'get_player_role'                      # <role> Client requests their player role.
ON_SET_PLAYER_READY = 'player_ready_status'                 # <ready> Client notifies the server that they are ready to start the game.
ON_ALL_PLAYERS_READY = 'all_players_ready'                  # Client asks the server if all players are ready to start the game.

# game logic
ON_MOVE_PLAYER = 'move_player'                              # Client requests to move their player.
ON_PICK_TASK = 'pick_task'                                  # Client requests to pick a task.
ON_COMPLETE_TASK = 'complete_task'                          # Client requests to complete a task.
ON_END_TURN = 'end_turn'                                    # Client requests to end their turn.
ON_ROLL_DICE = 'roll_dice'                                  # Client requests to roll the dice.
ON_USE_ABILITY = 'use_ability'                              # Client requests to use their ability.
ON_GET_SCOREBOARD = 'get_scoreboard'                        # Client requests the current scoreboard.
ON_GET_ROUND = 'get_round'                                  # Client requests the current round.
ON_GET_PLAYER_ACTIONS = 'get_player_actions'                # Client requests the current player's actions.

