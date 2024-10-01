# imports

class TaskCard:
    def __init__(self, name, card_description, type):
        self.name = name
        self.card_description = card_description
        self.type = type

    def getname(self):
        return self.name
    
    def get_description(self):
        return self.card_description
    
    def get_type(self):
        return self.type
    
    def assign_task(self, player):
        player.pick_task(self)

    def complete_task(self, player):
        player.complete_task(self)