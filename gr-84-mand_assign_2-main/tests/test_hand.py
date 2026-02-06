import unittest

from src.classes.hand import Hand
from src.classes.card import Card

class TestHand(unittest.TestCase):
    def test_is_flush_true(self):
        cards = [
            Card('H', 2),
            Card('H', 3),
            Card('H', 4),
            Card('H', 5),
            Card('H', 6)
        ]
        hand = Hand(cards)
        self.assertTrue(hand.is_flush())

    def test_is_flush_false(self):
        cards = [
            Card('H', 2),
            Card('H', 3),
            Card('H', 4),
            Card('H', 5),
            Card('D', 6)
        ]
        hand = Hand(cards)
        self.assertFalse(hand.is_flush())

    def test_is_flush_not_enough_cards(self):
        cards = [
            Card('H', 2),
            Card('H', 3),
            Card('H', 4),
            Card('H', 5)
        ]
        hand = Hand(cards)
        self.assertFalse(hand.is_flush())

    def test_str(self):
        cards = [
            Card('H', 2),
            Card('D', 3),
            Card('C', 4),
            Card('S', 5),
            Card('H', 6)
        ]
        hand = Hand(cards)
        self.assertEqual(str(hand), 'H2, D3, C4, S5, H6')

if __name__ == '__main__':
    unittest.main()