# imports

class Square:
    def __init__(self, chance, position):
        self.chance = chance
        self.position = position

    def isChance(self) -> bool:
        return self.chance
    
    def get_position(self):
        return self.position
    
    # If its a chance square, get a chance card
    def get_card(self):
        pass

