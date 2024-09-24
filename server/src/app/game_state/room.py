# imports

class Room:
    def __init__ (self, type, tasks_completed, players):
        self.type = type
        self.tasks_completed = tasks_completed
        self.players = players

    def get_type(self):
        return self.type

    def get_tasks_completed(self):
        return self.tasks_completed
    
    def get_players(self):
        return self.players
    
    def add_player(self, player):
        self.players.append(player)

    def remove_player(self, player):
        self.players.remove(player)

    def accept_task(self, task, player):
        pass

    def room_completed(self):
        pass
