import unittest
from server.src.app.game_state import chance_card as cc

class TestChanceCard(unittest.TestCase):
    def test_getname(self):
        card = cc.ChanceCard("card", "-1 round", "Lost a round", "Impact")
        self.assertEqual("card", card.getname())

    def test_get_effect(self):
        card = cc.ChanceCard("card", "-1 round", "Lost a round", "Impact")
        self.assertEqual("-1 round", card.get_effect())
    
    def test_get_description(self):
        card = cc.ChanceCard("card", "-1 round", "Lost a round", "Impact")
        self.assertEqual("Lost a round", card.get_description())

    def test_get_action(self):
        card = cc.ChanceCard("card", "-1 round", "Lost a round", "Impact")
        self.assertEqual("Impact", card.get_action())

if __name__ == '__main__':
    unittest.main()
