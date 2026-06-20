from .settings import *
import random
class PacMan(pygame.sprite.Sprite):
    def __init__(self,game_map,LIVES):
        super().__init__()
        self.speed=PM_INIT_SPD
        self.score=0
        self.lives=LIVES
        self.dir=STOP
        self.next_dir=STOP

        #随机初始坐标
        self.map=game_map
        mazeX,mazeY=self.map.GetMazeSize()
        x=random.randint(0,mazeX-1)
        y=random.randint(0,mazeY-1)
        while self.map.isWall(x,y):
            x=random.randint(0,mazeX-1)
            y=random.randint(0,mazeY-1)
        x*=GRID_SIZE
        y*=GRID_SIZE
        self.pos_x=x
        self.pos_y=y
        
        #动画关键帧
        self.frame={
            STOP:[loadImage("PacMan1.gif"),loadImage("PacMan2right.gif"),loadImage("PacMan3right.gif"),loadImage("PacMan4right.gif")],
            RIGHT:[loadImage("PacMan1.gif"),loadImage("PacMan2right.gif"),loadImage("PacMan3right.gif"),loadImage("PacMan4right.gif")],
            LEFT:[loadImage("PacMan1.gif"),loadImage("PacMan2left.gif"),loadImage("PacMan3left.gif"),loadImage("PacMan4left.gif")],
            UP:[loadImage("PacMan1.gif"),loadImage("PacMan2up.gif"),loadImage("PacMan3up.gif"),loadImage("PacMan4up.gif")],
            DOWN:[loadImage("PacMan1.gif"),loadImage("PacMan2down.gif"),loadImage("PacMan3down.gif"),loadImage("PacMan4down.gif")],
        }
        self.frameIndex=0
        self.animationTimer=0
        self.animationSpeed=ANIMATION_SPEED
        self.image=self.frame[self.dir][self.frameIndex]

        self.rect=self.image.get_rect(topleft=(x, y))
    
    def getScore(self):
        return self.score
    def getLives(self):
        return self.lives
    
    def getGridPos(self):
        gridX=(self.pos_x+GRID_SIZE//2)//GRID_SIZE
        gridY=(self.pos_y+GRID_SIZE//2)//GRID_SIZE
        return (gridX,gridY)
    
    def getRect(self):
        return self.rect
    
    def change_dir(self,dir):
        self.next_dir=dir

    def update(self,dt,ghost_list):
        eaten_fruit=None

        #动画更新
        self.animationTimer+=dt
        if self.animationTimer>=self.animationSpeed:
            self.animationTimer=0
            self.frameIndex=(self.frameIndex+1)%len(self.frame[self.dir])
            self.image=self.frame[self.dir][self.frameIndex]
        
        #撞墙判定（是否可以转向）
        if self.dir[0]==-self.next_dir[0] or self.dir[1]==-self.next_dir[1]:
            self.dir=self.next_dir
            
        elif self.pos_x % GRID_SIZE == 0 and self.pos_y % GRID_SIZE == 0:
            gridX = self.pos_x // GRID_SIZE + self.next_dir[0]
            gridY = self.pos_y // GRID_SIZE + self.next_dir[1]
            if not self.map.isWall(gridX, gridY):
                self.dir = self.next_dir

        #吃豆判定
        gridX=(self.pos_x+GRID_SIZE//2)//GRID_SIZE
        gridY=(self.pos_y+GRID_SIZE//2)//GRID_SIZE
        if self.map.isFruit(gridX,gridY):
            fruit=self.map.getFruits()[f"{gridX},{gridY}"]
            if fruit.getExist()==True:
                self.score+=fruit.getValue()
                fruit.setExist(False)
                eaten_fruit=fruit

        #碰撞检测
        #if self.lives>0: 
        #    for ghost in ghost_list:
        #        if self.rect.colliderect(ghost.getRect()):
        #            self.loseLife()
        #            ghost.reSpawn()
        #            break

        #移动
        if self.dir != STOP:
            new_x = self.pos_x + self.dir[0] * self.speed
            new_y = self.pos_y + self.dir[1] * self.speed
            if self.can_move_to(new_x, new_y):
                self.pos_x = new_x
                self.pos_y = new_y
        self.rect=self.image.get_rect(topleft=(self.pos_x, self.pos_y))
        return eaten_fruit
    
    def can_move_to(self, x, y):
        rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
        left = rect.left // GRID_SIZE
        right = (rect.right - 1) // GRID_SIZE
        top = rect.top // GRID_SIZE
        bottom = (rect.bottom - 1) // GRID_SIZE
        for gy in range(top, bottom + 1):
            for gx in range(left, right + 1):
                if self.map.isWall(gx, gy):
                    return False
        return True
    
    def loseLife(self):
        self.lives-=1

    def setSpeed(self,newSpeed):
        self.speed=newSpeed

    def draw(self,screen):
        screen.blit(self.image,self.rect)
