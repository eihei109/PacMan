from .settings import *
class Ui:
    def __init__(self):
        self.font1=pygame.font.Font(None,40)
    def draw(self,screen,score,lives,level,AllLevel):
        scoreText=self.font1.render(f"SCORE:{score}  LIVES:{lives}  LEVEL:{level}/{AllLevel}",True,white)
        screen.blit(scoreText,(0,0))
