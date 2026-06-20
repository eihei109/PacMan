from .State import *
class GameOver(State):
    def __init__(self, game,score=0):
        super().__init__(game)
        self.score=score
        self.font1=pygame.font.Font(None,70)
        self.font2=pygame.font.Font(None, 40)
        self.font3=pygame.font.Font(None, 30)

    def HandleEvent(self, events):
        for event in events:
            if event.type==KEYDOWN:
                if event.key==K_SPACE:
                    from . import Playing
                    self.game.ChangeState(Playing.Playing(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill(black)
        text=self.font1.render("GAME OVER",True,red)
        screen.blit(text,(screenWidth//2-text.get_width()//2,200))                              #字体位置硬编码
        score_text=self.font2.render(f"Score: {self.score}", True,white)
        screen.blit(score_text,(screenWidth//2-score_text.get_width()//2,300))
        tip=self.font3.render("Press SPACE to restart",True,gray)
        screen.blit(tip,(screenWidth//2-tip.get_width()//2,400))
    
