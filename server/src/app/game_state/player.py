# imports

from server.src.app.game_state import scoreboard


class Player:
    def __init__(self, name, role, position, tasks):
        self.name = name
        self.role = role
        self.position = position
        self.tasks = tasks

    def get_name(self) -> str:
        return self.name
    
    def get_role(self) -> str:
        return self.role
    
    def get_position(self) -> int:
        return self.position
    
    def get_tasks(self) -> list:
        return self.tasks
    
    def set_position(self, position):
        self.position = position
    
    def pick_task(self, task):
        # Check if there are tasks left to pick
        self.tasks.append(task)
        scoreboard.update_progress(task)


    def complete_task(self, task):
        # Check if the task is in the player's task list
        if task in self.tasks:
            # Remove the task from the player's task list
            self.tasks.remove(task)
            scoreboard.update_progress(task)
        else:
            raise ValueError("Task not found in player's task list")
