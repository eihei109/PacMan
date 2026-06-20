from .settings import *
from . import Fruit
import random
class Map:
    def __init__(self,Maze):
        self.maze=[row[:] for row in Maze]
        self.mazeWidth=len(self.maze[0])
        self.mazeHeight=len(self.maze)
        self.fruits={}

    def isWall(self,x,y):
        if x>=0 and x<self.mazeWidth and y>=0 and y<self.mazeHeight:
            return self.maze[y][x]==WALL
        return True
    
    def isFruit(self,x,y):
        if x>=0 and x<self.mazeWidth and y>=0 and y<self.mazeHeight:
            return self.maze[y][x]==FRUIT or self.maze[y][x]==FRIGHT_FRUIT
        return True
    
    def hasFruit(self):
        return any(fruit.getExist() for fruit in self.fruits.values())
    
    def WallDraw(self,screen):
        for y in range(self.mazeHeight):
            for x in range(self.mazeWidth):
                tile=self.maze[y][x]
                rect=pygame.Rect(x*GRID_SIZE,y*GRID_SIZE,GRID_SIZE,GRID_SIZE)
                if tile==WALL:
                    pygame.draw.rect(screen,WALL_COLOR,rect,5)
        
    
    def GetMazeSize(self):
        return self.mazeWidth,self.mazeHeight
    
    def fruitsSpawn(self,frightFruitCount=FF_COUNT):
        FruitPositions=[]
        for y in range(self.mazeHeight):
            for x in range(self.mazeWidth):
                tile=self.maze[y][x]
                if tile==FRUIT:
                    FruitPositions.append((x,y))

        FrightCount=min(frightFruitCount,len(FruitPositions))
        FrightPositions=set(random.sample(FruitPositions,FrightCount))

        for x,y in FruitPositions:
            key=f"{x},{y}"
            px=x*GRID_SIZE
            py=y*GRID_SIZE
            if (x,y) in FrightPositions:
                self.fruits[key]=Fruit.FrightFruit(px,py)
                self.maze[y][x]=FRIGHT_FRUIT
            else:
                self.fruits[key]=Fruit.Fruit(px,py)
    def fruitsDraw(self,screen):
        for k in self.fruits:
            self.fruits[k].draw(screen)
    def getFruits(self):
        return self.fruits
