from .settings import *
class Fruit:
    def __init__(self,x,y):
        self.pos_x=x
        self.pos_y=y
        self.value=F_VALUE
        self.exist=True
        self.type=FRUIT
    def getType(self):
        return self.type
    def getValue(self):
        return self.value
    def setExist(self,bool):
        self.exist=bool
    def getExist(self):
        return self.exist
    def draw(self,screen):
        if self.exist==True:
            X=self.pos_x+GRID_SIZE//2-F_WIDTH//2
            Y=self.pos_y+GRID_SIZE//2-F_WIDTH//2
            pygame.draw.rect(screen,F_COLOR,(X,Y,F_WIDTH,F_WIDTH))

class FrightFruit(Fruit):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.type=FRIGHT_FRUIT
        self.value*=MULTIPLE
        self.image=loadImage("FrightFruit.png",ZOOM_LEVEL)
        self.rect=self.image.get_rect(topleft=(x, y))
        

    def draw(self, screen):
        if self.exist:
            screen.blit(self.image,self.rect)

    def apply(self,ghosts):
        for ghost in ghosts:
            ghost.setState(SCARED)
