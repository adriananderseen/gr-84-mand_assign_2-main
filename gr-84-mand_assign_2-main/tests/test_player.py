import unittest

# Try importing classes directly
from src.classes.player import Player
from src.classes.hand import Hand
from src.classes.card import Card
from src.classes.card_receiver import CardReceiver
from src.classes.card_enum import CardSuit, CardRank

class TestPlayer(unittest.TestCase):
    """Comprehensive unit tests for the Player class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.player_name = "TestPlayer"
        self.default_chips = 1000
        self.custom_chips = 500
        
        # Create sample cards and hands for testing
        self.card1 = Card(CardSuit.HEARTS, CardRank.ACE)
        self.card2 = Card(CardSuit.SPADES, CardRank.KING)
        self.card3 = Card(CardSuit.DIAMONDS, CardRank.QUEEN)
        self.sample_cards = [self.card1, self.card2, self.card3]
        self.sample_hand = Hand(self.sample_cards)
    
    def tearDown(self):
        """Clean up after each test method."""
        # Reset any class-level variables if needed
        pass
    
    # =================== INITIALIZATION TESTS ===================
    
    def test_player_initialization_default_chips(self):
        """Test player initialization with default chip count."""
        player = Player(self.player_name)
        
        self.assertEqual(player.name, self.player_name)
        self.assertEqual(player.chips, self.default_chips)
        self.assertIsNone(player.hand)
    
    def test_player_initialization_custom_chips(self):
        """Test player initialization with custom chip count."""
        player = Player(self.player_name, self.custom_chips)
        
        self.assertEqual(player.name, self.player_name)
        self.assertEqual(player.chips, self.custom_chips)
        self.assertIsNone(player.hand)
    
    def test_player_initialization_zero_chips(self):
        """Test player initialization with zero chips."""
        player = Player(self.player_name, 0)
        
        self.assertEqual(player.name, self.player_name)
        self.assertEqual(player.chips, 0)
        self.assertIsNone(player.hand)
    
    def test_player_initialization_negative_chips(self):
        """Test player initialization with negative chips."""
        player = Player(self.player_name, -100)
        
        self.assertEqual(player.name, self.player_name)
        self.assertEqual(player.chips, -100)
        self.assertIsNone(player.hand)
    
    def test_player_inheritance(self):
        """Test that Player properly inherits from CardReceiver."""
        player = Player(self.player_name)
        
        self.assertIsInstance(player, CardReceiver)
        self.assertTrue(hasattr(player, 'receive_hand'))
    
    # =================== NAME FUNCTIONALITY TESTS ===================
    
    def test_get_name(self):
        """Test getting player name."""
        player = Player(self.player_name)
        
        self.assertEqual(player.get_name(), self.player_name)
    
    def test_get_name_empty_string(self):
        """Test getting player name when name is empty string."""
        player = Player("")
        
        self.assertEqual(player.get_name(), "")
    
    def test_get_name_special_characters(self):
        """Test getting player name with special characters."""
        special_name = "Player@123!#$"
        player = Player(special_name)
        
        self.assertEqual(player.get_name(), special_name)
    
    def test_name_immutability_through_getter(self):
        """Test that name cannot be modified through getter."""
        player = Player(self.player_name)
        original_name = player.get_name()
        
        # Attempting to modify returned name shouldn't affect player name
        returned_name = player.get_name()
        returned_name = "ModifiedName"
        
        self.assertEqual(player.get_name(), original_name)
        self.assertNotEqual(player.get_name(), "ModifiedName")
    
    # =================== HAND FUNCTIONALITY TESTS ===================
    
    def test_receive_hand_valid_hand(self):
        """Test receiving a valid hand."""
        player = Player(self.player_name)
        
        player.receive_hand(self.sample_hand)
        
        self.assertEqual(player.hand, self.sample_hand)
        self.assertIsInstance(player.hand, Hand)
    
    def test_receive_hand_none(self):
        """Test receiving None as hand."""
        player = Player(self.player_name)
        
        player.receive_hand(None)
        
        self.assertIsNone(player.hand)
    
    def test_receive_hand_replace_existing(self):
        """Test replacing an existing hand with a new one."""
        player = Player(self.player_name)
        
        # Set initial hand
        player.receive_hand(self.sample_hand)
        self.assertEqual(player.hand, self.sample_hand)
        
        # Replace with new hand
        new_cards = [Card(CardSuit.CLUBS, CardRank.JACK), Card(CardSuit.HEARTS, CardRank.TEN)]
        new_hand = Hand(new_cards)
        player.receive_hand(new_hand)
        
        self.assertEqual(player.hand, new_hand)
        self.assertNotEqual(player.hand, self.sample_hand)
        
    # =================== STRING REPRESENTATION TESTS ===================
    
    def test_str_no_hand(self):
        """Test string representation when player has no hand."""
        player = Player(self.player_name, self.custom_chips)
        player_str = str(player)
        
        expected = f"{self.player_name} (Chips: {self.custom_chips}, Hand: None)"
        self.assertEqual(player_str, expected)
    
    def test_str_with_hand(self):
        """Test string representation when player has a hand."""
        player = Player(self.player_name, self.custom_chips)
        player.receive_hand(self.sample_hand)
        player_str = str(player)
        
        expected = f"{self.player_name} (Chips: {self.custom_chips}, Hand: {self.sample_hand})"
        self.assertEqual(player_str, expected)
    
    def test_str_zero_chips(self):
        """Test string representation with zero chips."""
        player = Player(self.player_name, 0)
        player_str = str(player)
        
        expected = f"{self.player_name} (Chips: 0, Hand: None)"
        self.assertEqual(player_str, expected)
    
    def test_str_negative_chips(self):
        """Test string representation with negative chips."""
        player = Player(self.player_name, -50)
        player_str = str(player)
        
        expected = f"{self.player_name} (Chips: -50, Hand: None)"
        self.assertEqual(player_str, expected)
    
    # =================== EDGE CASE TESTS ===================
    
    def test_multiple_hand_assignments(self):
        """Test multiple hand assignments."""
        player = Player(self.player_name)
        
        # Assign multiple hands sequentially
        hand1 = Hand([Card(CardSuit.HEARTS, CardRank.ACE)])
        hand2 = Hand([Card(CardSuit.SPADES, CardRank.KING), Card(CardSuit.DIAMONDS, CardRank.QUEEN)])
        hand3 = Hand([Card(CardSuit.CLUBS, CardRank.JACK)])
        
        player.receive_hand(hand1)
        self.assertEqual(player.hand, hand1)
        
        player.receive_hand(hand2)
        self.assertEqual(player.hand, hand2)
        
        player.receive_hand(hand3)
        self.assertEqual(player.hand, hand3)
    
    def test_large_chip_values(self):
        """Test player with very large chip values."""
        large_chips = 999999999
        player = Player(self.player_name, large_chips)
        
        self.assertEqual(player.chips, large_chips)
        self.assertIn(str(large_chips), str(player))
    
    def test_unicode_name(self):
        """Test player with unicode characters in name."""
        unicode_name = "Jöhn Döe 🃏"
        player = Player(unicode_name)
        
        self.assertEqual(player.get_name(), unicode_name)
        self.assertIn(unicode_name, str(player))
    
    # =================== NEGATIVE TEST CASES ===================
    
    def test_invalid_hand_type(self):
        """Test receiving invalid hand type (should accept any type)."""
        player = Player(self.player_name)
        
        # Player.receive_hand doesn't validate input type
        # This tests the current implementation behavior
        invalid_hand = "not_a_hand"
        player.receive_hand(invalid_hand)
        
        self.assertEqual(player.hand, invalid_hand)
    
    def test_name_modification_direct(self):
        """Test direct modification of player name."""
        player = Player(self.player_name)
        original_name = player.name
        
        # Direct modification should be possible (no protection in current implementation)
        player.name = "ModifiedName"
        
        self.assertEqual(player.name, "ModifiedName")
        self.assertNotEqual(player.name, original_name)
        self.assertEqual(player.get_name(), "ModifiedName")
    
    def test_chips_modification_direct(self):
        """Test direct modification of player chips."""
        player = Player(self.player_name, self.default_chips)
        
        # Direct modification should be possible
        player.chips = 2000
        
        self.assertEqual(player.chips, 2000)
        self.assertIn("2000", str(player))
    
    # =================== INTEGRATION TESTS ===================
    
    def test_player_game_simulation(self):
        """Test a simple game simulation with the player."""
        player = Player("GamePlayer", 1000)
        
        # Initial state
        self.assertIsNone(player.hand)
        self.assertEqual(player.chips, 1000)
        
        # Receive initial hand
        initial_hand = Hand([Card(CardSuit.HEARTS, CardRank.ACE), Card(CardSuit.SPADES, CardRank.KING)])
        player.receive_hand(initial_hand)
        self.assertEqual(player.hand, initial_hand)
        
        # Simulate betting (chips reduction)
        player.chips -= 100
        self.assertEqual(player.chips, 900)
        
        # Receive new hand
        new_hand = Hand([Card(CardSuit.DIAMONDS, CardRank.QUEEN), Card(CardSuit.CLUBS, CardRank.JACK), Card(CardSuit.HEARTS, CardRank.TEN)])
        player.receive_hand(new_hand)
        self.assertEqual(player.hand, new_hand)
        
        # Simulate winning (chips increase)
        player.chips += 200
        self.assertEqual(player.chips, 1100)
    
    def test_multiple_players_independence(self):
        """Test that multiple player instances are independent."""
        player1 = Player("Player1", 500)
        player2 = Player("Player2", 1000)
        
        hand1 = Hand([Card(CardSuit.HEARTS, CardRank.ACE)])
        hand2 = Hand([Card(CardSuit.SPADES, CardRank.KING)])

        player1.receive_hand(hand1)
        player2.receive_hand(hand2)
        
        # Verify independence
        self.assertNotEqual(player1.name, player2.name)
        self.assertNotEqual(player1.chips, player2.chips)
        self.assertNotEqual(player1.hand, player2.hand)
        
        # Modify one player
        player1.chips = 0
        player1.receive_hand(None)
        
        # Other player should be unaffected
        self.assertEqual(player2.chips, 1000)
        self.assertEqual(player2.hand, hand2)


def create_player(name="DefaultPlayer", chips=1000):
    """Helper function to create a player instance."""
    return Player(name, chips)


if __name__ == '__main__':
    # Configure test runner
    unittest.main(verbosity=2, buffer=True)