import unittest

from src.classes.deck import Deck

class TestDeck(unittest.TestCase):

    def setUp(self):
        self.deck = Deck()

    def test_deck_initialization(self):
        self.assertEqual(len(self.deck.cards), 52)
        suits = ['S', 'H', 'D', 'C']
        ranks = list(range(1, 14))
        for card in self.deck.cards:
            self.assertIn(card.suit, suits)
            self.assertIn(card.rank, ranks)

    def test_str_method(self):
        deck_str = str(self.deck)
        self.assertIsInstance(deck_str, str)
        self.assertEqual(len(deck_str.split(', ')), 52)

if __name__ == '__main__':
    unittest.main()