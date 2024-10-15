# imports

class Role:
    def __init__(self, name, skill, description):
        self.name = name
        self.skill = skill
        self.description = description

    def get_name(self) -> str:
        return self.name
    
    def get_skill(self) -> str:
        return self.skill

    def get_description(self) -> str:
        return self.description

    def use_skill(self, player):
        pass