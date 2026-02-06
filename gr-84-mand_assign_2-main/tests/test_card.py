import unittest

from src.classes.card_enum import CardSuit, CardRank
from src.classes.card import Card
class TestCard(unittest.TestCase):

    # Test cases for the Card class
    
    # Test case 1: Create H5 and check its attributes and string representation
    def test_valid_card(self):
        card = Card(CardSuit.HEARTS, CardRank.FIVE)
        self.assertEqual(card.get_suit(), CardSuit.HEARTS)
        self.assertEqual(card.get_rank(), CardRank.FIVE)
        self.assertEqual(str(card), 'H5')

    # Test case 2: Create X5 and check that it raises ValueError for invalid suit
    def test_invalid_suit(self):
        with self.assertRaises(ValueError) as context:
            Card('X', CardRank.FIVE)
        self.assertEqual(str(context.exception), "Parameter suit must be one of H, D, C or S")

    # Test case 3: Create H0 and H14 and check that they raise ValueError for invalid face
    def test_invalid_rank(self):
        with self.assertRaises(ValueError) as context:
            Card(CardSuit.HEARTS, 0)
        self.assertEqual(str(context.exception), "Parameter rank must be a number between 1 to 13")

        with self.assertRaises(ValueError) as context:
            Card(CardSuit.HEARTS, 14)
        self.assertEqual(str(context.exception), "Parameter rank must be a number between 1 to 13")
    
    # Test case 4: Test equality and inequality of Card instances
    def test_equality(self):
        card1 = Card(CardSuit.HEARTS, CardRank.FIVE)
        card2 = Card(CardSuit.HEARTS, CardRank.FIVE)
        card3 = Card(CardSuit.DIAMONDS, CardRank.FIVE)
        self.assertEqual(card1, card2)
        self.assertNotEqual(card1, card3)

if __name__ == '__main__':
    #import sys
    #print("Running Card class unit tests...")
    #print(sys.path)
    unittest.main()