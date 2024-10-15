# imports

class Role:
    def __init__(self, name, skill, description):
        self.name = name
        self.skill = skill
        self.description = description

    def get_name(self):
        return self.name
    
    def get_skill(self):
        return self.skill

    def get_description(self):
        return self.description

    def use_skill(self, player):
        pass