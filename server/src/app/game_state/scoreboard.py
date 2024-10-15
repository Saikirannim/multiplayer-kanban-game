# imports

class Scoreboard:
    def __init__(self, todo, doing, done):
        self.todo = todo
        self.doing = doing
        self.done = done

    def update_progress(self, task_card):
        # Check if the task card is in the todo list
        # If it is, move it to the doing list as it has been picked up by a player
        if task_card in self.todo:
            self.todo.remove(task_card)
            self.doing.append(task_card)
        # Check if the task card is in the doing list
        # If it is, move it to the done list as it has been completed by a player
        elif task_card in self.doing:
            self.doing.remove(task_card)
            self.done.append(task_card)
        # If the task card is not in the todo or doing list, raise an error
        else:
            raise ValueError("Task not found in scoreboard")
        
    def get_todo(self) -> list:
        return self.todo
    
    def get_doing(self) -> list:
        return self.doing
    
    def get_done(self) -> list:
        return self.done
    
    def is_complete(self) -> bool:
        return len(self.done) == 20