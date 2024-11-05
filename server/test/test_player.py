import unittest
from server.src.app.game_state import player as p
from server.src.app.game_state import task_card as tc
from server.src.app.game_state import scoreboard as sb

class TestPlayer(unittest.TestCase):
    def test_get_name(self):
        player = p.Player("Player 1", "Developer", 1, [])
        self.assertEqual("Player 1", player.get_name())

    def test_get_role(self):
        player = p.Player("Player 1", "Developer", 1, [])
        self.assertEqual("Developer", player.get_role())

    def test_get_position(self):
        player = p.Player("Player 1", "Developer", 1, [])
        self.assertEqual(1, player.get_position())

    def test_get_name(self):
        player = p.Player("Player 1", "Developer", 1, [])
        self.assertEqual([], player.get_tasks())

    def test_set_position(self):
        player = p.Player("Player 1", "Developer", 1, [])
        player.set_position(10)
        self.assertEqual(10, player.get_position())

if __name__ == '__main__':
    unittest.main()
