from abc import abstractmethod
from .game_participant import GameParticipant

class CardReceiver(GameParticipant):
    @abstractmethod  
    def receive_hand(self, hand):
        pass