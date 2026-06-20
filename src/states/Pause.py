from .State import *
class Pause(State):
    def __init__(self, game):
        super().__init__(game)
        self.font=pygame.font.Font(None,70)
    
    def HandleEvent(self, events):
        for event in events:
            if event.type==KEYDOWN:
                if event.key==K_SPACE:
                    self.game.ChangeState(self.game.PreviousState)                  #返回游戏中状态
    
    def update(self, dt):
        pass

    def draw(self, screen):
        self.game.PreviousState.draw(screen)
        overlay=pygame.Surface((screenWidth,screenHeight))
        overlay.set_alpha(128)
        overlay.fill(black)
        screen.blit(overlay, (0,0))
        text=self.font.render("PAUSED",True,white)
        screen.blit(text,(screenWidth//2-text.get_width()//2,screenHeight//2-text.get_height()//2))