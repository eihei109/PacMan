from .State import *
from . import Playing
class Menu(State):
    def __init__(self, game):
        super().__init__(game)
        self.font1=pygame.font.Font(None,70)
        self.font2=pygame.font.Font(None, 40)

    def HandleEvent(self, events):
        for event in events:
            if event.type==KEYDOWN:
                if event.key==K_SPACE:
                    self.game.ChangeState(Playing.Playing(self.game))
    
    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill(black)
        title=self.font1.render("PAC MAN",True,yellow)
        screen.blit(title,(screenWidth//2-title.get_width()//2,200))                        #硬编码
        tip=self.font2.render("Press SPACE to Start",True,white)
        screen.blit(tip,(screenWidth//2-tip.get_width()//2,400))