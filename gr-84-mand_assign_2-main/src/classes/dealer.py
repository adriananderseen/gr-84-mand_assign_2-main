import random

from .card_dealer import CardDealer
from .card_receiver import CardReceiver
from .hand import Hand

class Dealer(CardDealer, CardReceiver):
    pass