from enum import IntEnum

from enum import StrEnum


class CardRank(IntEnum):
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    DAME = 12 
    KING = 13
    
class CardSuit(StrEnum):
    SPADES = 'S'
    HEARTS = 'H'
    DIAMONDS = 'D'
    CLUBS = 'C'

    @classmethod
    def from_str(cls, suit: str):
        """Return a CardSuit from various string representations.

        Accepts single-letter codes ('S','H','D','C'), full names
        ('Spades','Hearts','Diamonds','Clubs') and common capitalization.
        """
        if not isinstance(suit, str):
            raise TypeError('suit must be a string')
        
        suit_clean = suit.strip().upper()
        mapping = {
            'S': cls.SPADES,
            'SPADES': cls.SPADES,
            'H': cls.HEARTS,
            'HEARTS': cls.HEARTS,
            'D': cls.DIAMONDS,
            'DIAMONDS': cls.DIAMONDS,
            'C': cls.CLUBS,
            'CLUBS': cls.CLUBS,
        }

        try:
            return mapping[suit_clean]
        except KeyError:
            raise ValueError(f'Unknown suit: {suit}')
