import unittest

from src.classes.dealer import Dealer
from src.classes.deck import Deck
from src.classes.player import Player

class TestDealer(unittest.TestCase):
    """
    Unit tests for the Dealer class.
    Tests both positive and negative scenarios for singleton behavior,
    card dealing, and deck management.
    """
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Reset singleton instance for clean tests
        Dealer._instance = None
        Dealer._initialized = False
        self.deck = Deck()
        self.player = Player("TestPlayer", 1000)
    
    def create_dealer(self, deck=None, name="Dealer"):
        """Helper method to properly create dealer instances."""
        if deck is None:
            deck = self.deck
        
        # Reset singleton for new creation
        Dealer._instance = None
        Dealer._initialized = False
        
        # Create dealer instance properly
        dealer = Dealer.__new__(Dealer, name)
        dealer.__init__(deck, name)
        return dealer
    
    def tearDown(self):
        """Clean up after each test method."""
        # Reset singleton for next test
        Dealer._instance = None
        Dealer._initialized = False
    
    # POSITIVE TESTS
    
    def test_dealer_creation_with_deck(self):
        """Test successful dealer creation with a deck."""
        dealer = self.create_dealer(self.deck, "TestDealer")
        
        self.assertEqual(dealer.get_name(), "TestDealer")
        self.assertEqual(dealer.deck, self.deck)
        self.assertEqual(len(dealer.dealt_hands), 0)
    
    def test_dealer_creation_default_name(self):
        """Test dealer creation with default name."""
        dealer = self.create_dealer(self.deck)
        
        self.assertEqual(dealer.get_name(), "Dealer")
    
    def test_singleton_behavior(self):
        """Test that only one dealer instance can exist."""
        dealer1 = self.create_dealer(self.deck, "FirstDealer")
        
        # Try to create second dealer - should get same instance
        # Don't reset singleton this time to test the singleton behavior
        dealer2 = Dealer.__new__(Dealer, "SecondDealer")
        dealer2.__init__(Deck(), "SecondDealer")  # This shouldn't change anything due to singleton
        
        # Both references should point to the same object
        self.assertIs(dealer1, dealer2)
        self.assertEqual(dealer1.get_name(), "FirstDealer")  # Name shouldn't change
        self.assertEqual(dealer2.get_name(), "FirstDealer")  # Same instance
    
    # NEGATIVE TESTS
    
    def test_deal_hand_zero_cards(self):
        """Test dealing zero cards (should raise ValueError)."""
        dealer = Dealer(self.deck)
        
        with self.assertRaises(ValueError) as context:
            dealer.deal_hand(0)
        
        self.assertIn("Parameter n must be a number between 1 and 52", str(context.exception))
    
    def test_deal_hand_negative_cards(self):
        """Test dealing negative number of cards (should raise ValueError)."""
        dealer = Dealer(self.deck)
        
        with self.assertRaises(ValueError) as context:
            dealer.deal_hand(-5)
        
        self.assertIn("Parameter n must be a number between 1 and 52", str(context.exception))
    
    def test_deal_hand_too_many_cards(self):
        """Test dealing more than 52 cards (should raise ValueError)."""
        dealer = Dealer(self.deck)
        
        with self.assertRaises(ValueError) as context:
            dealer.deal_hand(53)
        
        self.assertIn("Parameter n must be a number between 1 and 52", str(context.exception))
    
    def test_deal_hand_not_enough_cards_in_deck(self):
        """Test dealing when deck doesn't have enough cards."""
        dealer = Dealer(self.deck)
        
        # Deal most cards first
        dealer.deal_hand(50)
        
        # Now try to deal more than remaining
        with self.assertRaises(ValueError) as context:
            dealer.deal_hand(5)  # Only 2 cards left in deck
        
        self.assertIn("Not enough cards in the deck", str(context.exception))
    
    def test_deal_to_player_insufficient_cards(self):
        """Test dealing to player when deck has insufficient cards."""
        dealer = Dealer(self.deck)
        
        # Exhaust most of the deck
        dealer.deal_hand(50)
        
        # Try to deal 5 cards to player (only 2 left)
        with self.assertRaises(ValueError):
            dealer.deal_to_player(self.player, 5)
    
    def test_deal_to_player_none_player(self):
        """Test dealing to None player."""
        dealer = Dealer(self.deck)
        
        # This should work but player.receive_hand(hand) will fail
        with self.assertRaises(AttributeError):
            dealer.deal_to_player(None, 5)
    
    def test_multiple_deals_track_correctly(self):
        """Test that multiple deals are tracked correctly."""
        dealer = Dealer(self.deck)
        player1 = Player("Player1")
        player2 = Player("Player2")
        
        dealer.deal_to_player(player1, 3)
        dealer.deal_to_player(player2, 4)
        
        self.assertEqual(len(dealer.dealt_hands), 2)
        self.assertEqual(dealer.dealt_hands[0][0], player1)
        self.assertEqual(dealer.dealt_hands[1][0], player2)
        self.assertEqual(len(dealer.dealt_hands[0][1].cards), 3)
        self.assertEqual(len(dealer.dealt_hands[1][1].cards), 4)
    
if __name__ == '__main__':
    # Run the tests
    unittest.main(verbosity=2)