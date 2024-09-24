#imports

class ChanceCard:
    def __init__(self, name, card_effect, card_description, card_impact):
        self.name = name
        self.card_effect = card_effect
        self.card_description = card_description
        self.card_impact = card_impact

    def getname(self):
        return self.name
    
    def get_effect(self):
        return self.card_effect
    
    def get_description(self):
        return self.card_description
    
    def get_action(self):
        return self.card_impact
    
    def apply_card(self, player):
        self.card_impact(player)

