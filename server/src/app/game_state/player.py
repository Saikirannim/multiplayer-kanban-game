# imports

from server.src.app.game_state import scoreboard


class Player:
    def __init__(self, name, role=None, position=None):
        self.name = name
        self.role = role
        self.position = position
        self.is_active = False 
        # self.tasks = tasks
    
    def move_to_position(self, target_position):
        """
        Update the player's position.
        
        Args:
            target_position (int): The new position of the player.
        """
        self.position = target_position
        print(f"{self.name} moved to position {self.position}")

    def __repr__(self):
        return f"Player(name={self.name}, role={self.role}, position={self.position}, is_active={self.is_active})"
    
    def set_active(self, active=True):
        self.is_active = active

    def move_to(self, new_position):
        self.position = new_position

    def get_name(self) -> str:
        return self.name
    
    def get_role(self) -> str:
        return self.role
    
    def get_position(self) -> int:
        return self.position
    
    def get_tasks(self) -> list:
        return self.tasks
    
    def set_position(self, new_position):
        self.position = new_position

    def set_role(self, role):
        self.role = role
    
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
