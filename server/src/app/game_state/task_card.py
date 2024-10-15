# imports

class TaskCard:
    def __init__(self, name, card_description, type):
        self.name = name
        self.card_description = card_description
        self.type = type

    def getname(self) -> str:
        return self.name
    
    def get_description(self) -> str:
        return self.card_description
    
    def get_type(self) -> str:
        return self.type
    
    def assign_task(self, player):
        player.pick_task(self)

    def complete_task(self, player):
        player.complete_task(self)