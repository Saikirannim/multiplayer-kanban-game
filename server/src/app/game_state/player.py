# imports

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
    
    def pick_task(self, task):
        pass

    def complete_task(self, task):
        pass
