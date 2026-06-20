from ..settings import *
class State:
    def __init__(self,game):
        self.game=game
        self.NextState=None

    def HandleEvent(self,events):
        pass
    
    def update(self,dt):
        pass

    def draw(self,screen):
        pass

    def enter(self):
        pass

    def exit(self):
        pass
