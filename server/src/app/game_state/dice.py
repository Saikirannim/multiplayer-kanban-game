import random as rnd

class Dice:
    """
    The dice method is the 2 dice that will be rolled that the game will use.
    When rolled, the dice will give 2 numbers between 1 and 6 which the player can move in a range from the lower number to the higher number.
    If both the dice roll the same number, then the player can move 1 to the number rolled on both die.
    """
    def __init__(self):
        """Constructor
        """
        self.dice = [rnd.randint(1,6), rnd.randint(1,6)]
    
    def roll_dice(self):
        """Method that rolls 2 dice
        """
        self.dice[0] = rnd.randint(1, 6)
        self.dice[1] = rnd.randint(1, 6)
    
    def get_dice(self):
        """Getter method for dice

        Returns:
            list: list with values of both dice
        """
        return self.dice

