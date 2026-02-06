from abc import abstractmethod

from .game_participant import GameParticipant

class CardDealer(GameParticipant):
    @abstractmethod
    def deal_to_player(self, player, num_cards):
        pass