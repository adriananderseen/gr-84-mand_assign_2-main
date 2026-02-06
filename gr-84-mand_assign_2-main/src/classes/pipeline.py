from functools import reduce

class Pipeline:
    def __init__(self, players):
        self.players = players
    
    def filter(self, func):
        return Pipeline(filter(func, self.players))

    def map(self, func):
        return Pipeline(map(func, self.players))

    def reduce(self, func, initial=0):
        return reduce(func, self.players, initial)

    def to_list(self):
        return list(self.players)


