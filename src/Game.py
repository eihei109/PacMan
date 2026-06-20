from .settings import *
class Game:
    def __init__(self):
        self.screen=pygame.display.set_mode((screenWidth,screenHeight))
        pygame.display.set_caption("Pac Man")
        self.clock=pygame.time.Clock()
        self.running=True
        self.state=None
        self.PreviousState=None
        self.levelIndex=0
        self.totalScore=0

    def getLevelConfig(self):
        return LEVELS[self.levelIndex]

    def getLevelNumber(self):
        return self.levelIndex+1

    def isLastLevel(self):
        return self.levelIndex==len(LEVELS)-1

    def nextLevel(self):
        if not self.isLastLevel():
            self.levelIndex+=1

    def getAllLevel(self):
        return len(LEVELS)

    def addScore(self,score):
        self.totalScore+=score

    def getTotalScore(self):
        return self.totalScore

    def restartGame(self):
        self.levelIndex=0
        self.totalScore=0

    def ChangeState(self,NewState,PushPrevious=False):
        if self.state:
            self.state.exit()
        if PushPrevious and self.state:
            self.PreviousState=self.state
        self.state=NewState
        self.state.enter()

    def run(self):
        while self.running:
            dt=self.clock.tick(screenFPS)/1000.0
            events=pygame.event.get()
            for event in events:
                if event.type==QUIT:
                    self.running=False
                    return
                elif event.type==KEYDOWN:
                    if event.key==K_ESCAPE:
                        self.running=False
                        return
            
            if self.state:
                self.state.HandleEvent(events)
                self.state.update(dt)
                self.state.draw(self.screen)

            pygame.display.update()

        pygame.quit()
        sys.exit()
