from abc import ABC, abstractmethod

class GameParticipant(ABC):
    """Interface for alle som kan delta i spillet"""
    
    @abstractmethod
    def get_name(self):
        pass