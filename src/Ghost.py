from .settings import *
import random
from collections import deque
class Ghost(pygame.sprite.Sprite):
    def __init__(self,game_map):
        super().__init__()
        self.speed=G_SPD
        self.dir=STOP
        self.next_dir=STOP
        self.state=COMMON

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
            COMMON:[loadImage("Ghost1.gif"),loadImage("Ghost2.gif")],
            SCARED:[loadImage("GhostScared1.gif"),loadImage("GhostScared2.gif")]
        }
        self.frameIndex=0
        self.animationTimer=0
        self.animationSpeed=ANIMATION_SPEED
        self.image=self.frame[self.state][self.frameIndex]

        self.rect=self.image.get_rect(topleft=(x, y))

    def BFS_NextDir(self,startGrid,targetGrid):
        if startGrid==targetGrid:
            return STOP
        queue=deque()
        queue.append((startGrid,[]))
        visited=set()
        visited.add(startGrid)
        while queue:
            (cX,cY),path=queue.popleft()
            if (cX,cY)==targetGrid:
                if path:
                    return path[0]
                else:
                    return STOP
            for dx,dy in [UP,DOWN,LEFT,RIGHT]:
                nx,ny=cX+dx,cY+dy
                if not self.map.isWall(nx,ny) and (nx,ny) not in visited:
                    visited.add((nx,ny))
                    newPath=path+[(dx,dy)]
                    queue.append(((nx,ny),newPath))
        return STOP
    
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

    def getRect(self):
        return self.rect
    
    def reSpawn(self):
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
        self.rect=self.image.get_rect(topleft=(x, y))

    def update(self,dt,PM_grid_pos):
        #动画更新
        self.animationTimer+=dt
        if self.animationTimer>=self.animationSpeed:
            self.animationTimer=0
            self.frameIndex=(self.frameIndex+1)%len(self.frame[self.state])
            self.image=self.frame[self.state][self.frameIndex]

        #寻路
        if self.pos_x%GRID_SIZE==0 and self.pos_y%GRID_SIZE==0:
            current_grid_x=self.pos_x//GRID_SIZE
            current_grid_y=self.pos_y//GRID_SIZE
            newDir=self.BFS_NextDir((current_grid_x,current_grid_y),PM_grid_pos)
            if newDir!=STOP:
                self.dir=newDir

        #移动
        if self.dir!=STOP and self.state!=SCARED:
            newX=self.pos_x+self.dir[0]*self.speed
            newY=self.pos_y+self.dir[1]*self.speed
            if self.can_move_to(newX,newY):
                self.pos_x,self.pos_y=newX,newY

        self.rect=self.image.get_rect(topleft=(self.pos_x, self.pos_y))

    def setState(self,state):
        self.state=state

    def getState(self):
        return self.state
    
    def setSpeed(self,newSpeed):
        self.speed=newSpeed

    def draw(self,screen):
        screen.blit(self.image,self.rect)
