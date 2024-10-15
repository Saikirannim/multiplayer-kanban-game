# imports

class Square:
    def __init__(self, isChance):
        self.isChance = isChance
        self.rooms = []

    def getIsChance(self) -> bool:
        return self.isChance
    
    def getIsRoom(self) -> list:
        return self.rooms
    
    def setAddRoom(self, room):
        self.rooms.append(room)
    
    # If its a chance square, get a chance card
    def get_card(self):
        pass

