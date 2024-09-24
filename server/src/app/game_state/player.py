# imports

from server.src.app.game_state import scoreboard


class Player:
    def __init__(self, name, role, position, tasks):
        self.name = name
        self.role = role
        self.position = position
        self.tasks = tasks

    def get_name(self):
        return self.name
    
    def get_role(self):
        return self.role
    
    def get_position(self):
        return self.position
    
    def get_tasks(self):
        return self.tasks
    
    def pick_task(self, tasks_list):
        # Check if there are tasks left to pick
        if tasks_list.len() != 0:
            task = tasks_list.pop()
            self.tasks.append(task)
            scoreboard.update_progress(self, task)
        else:
            raise ValueError("No tasks left to pick")
        

    def complete_task(self, task):
        # Check if the task is in the player's task list
        if task in self.tasks:
            # Remove the task from the player's task list
            self.tasks.remove(task)
            scoreboard.update_progress(self, task)
        else:
            raise ValueError("Task not found in player's task list")
