from .State import *
class Victory(State):
    def __init__(self, game,score=0,RestLives=0):
        super().__init__(game)
        self.score=score
        self.ResLives=RestLives
        self.font1=pygame.font.Font(None,70)
        self.font2=pygame.font.Font(None, 40)
        self.font3=pygame.font.Font(None, 30)

    def HandleEvent(self, events):
        for event in events:
            if event.type==KEYDOWN:
                if event.key==K_SPACE:
                    if self.game.isLastLevel():
                        from . import GameClear
                        self.game.ChangeState(GameClear.GameClear(self.game))
                    else:
                        from . import Playing
                        self.game.nextLevel()
                        self.game.ChangeState(Playing.Playing(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill(black)
        text=self.font1.render("Victory!",True,red)
        screen.blit(text,(screenWidth//2-text.get_width()//2,200))                              #字体位置硬编码
        score_text=self.font2.render(f"Score: {self.score} RestLives:{self.ResLives}", True,white)
        screen.blit(score_text,(screenWidth//2-score_text.get_width()//2,300))
        if self.game.isLastLevel():
            tip=self.font3.render("Press SPACE to finish",True,gray)
        else:
            tip=self.font3.render("Press SPACE for next level",True,gray)
        screen.blit(tip,(screenWidth//2-tip.get_width()//2,400))
