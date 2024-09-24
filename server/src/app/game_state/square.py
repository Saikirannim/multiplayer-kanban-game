# imports

class Square:
    def __init__(self, type, position):
        self.type = type
        self.position = position

    def get_type(self):
        return self.type
    
    def get_position(self):
        return self.position
    
    # If its a chance square, get a chance card
    def get_card(self):
        pass

