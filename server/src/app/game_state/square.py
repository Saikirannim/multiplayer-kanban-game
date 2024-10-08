# imports

class Square:
    def __init__(self, isChance, isRoom, position):
        self.isChance = isChance
        self.isRoom = isRoom
        self.room = None
        self.position = position

    def getIsChance(self) -> bool:
        return self.isChance
    
    def getIsRoom(self) -> bool:
        return self.isRoom
    
    def setRoom(self, room):
        if self.isRoom == True:
            self.room = room
    
    def get_position(self):
        return self.position
    
    # If its a chance square, get a chance card
    def get_card(self):
        pass

