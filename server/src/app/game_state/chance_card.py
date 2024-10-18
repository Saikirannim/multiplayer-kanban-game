#imports

class ChanceCard:
    def __init__(self, name, card_effect, card_description, card_impact):
        self.name = name
        self.card_effect = card_effect
        self.card_description = card_description
        self.card_impact = card_impact

    def getname(self) -> str:
        return self.name
    
    def get_effect(self) -> str:
        return self.card_effect
    
    def get_description(self) -> str:
        return self.card_description
    
    def get_action(self) -> str:
        return self.card_impact
    
    def apply_card(self, player):
        self.card_impact(player)

