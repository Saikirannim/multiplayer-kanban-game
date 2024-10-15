# imports

class Room:
    def __init__ (self, type, tasks_completed, players):
        self.type = type
        self.tasks_completed = tasks_completed
        self.players = players

    def get_type(self) -> str:
        return self.type

    def get_tasks_completed(self) -> list:
        return self.tasks_completed
    
    def get_players(self) -> list:
        return self.players
    
    def add_player(self, player):
        self.players.append(player)

    def remove_player(self, player):
        self.players.remove(player)

    def accept_task(self, task, player):
        # Check if the task is of the same type as the room and if the task has not been completed
        if task not in self.tasks_completed and task.get_type() == self.type:
            task.complete_task(player)
            self.tasks_completed.append(task)
        else:
            raise ValueError("Task cannot be accepted")

    def room_completed(self) -> bool:
        #check the ammount of tasks completed based on type
        if self.type == "1":
            return len(self.tasks_completed) == 5
        elif self.type == "2":
            return len(self.tasks_completed) == 8
        elif self.type == "3":
            return len(self.tasks_completed) == 4
        elif self.type == "4":
            return len(self.tasks_completed) == 3
        else:
            return False
