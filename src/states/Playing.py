from .State import *
from .. import Player
from .. import Map
from .. import Ui
from .. import Ghost
from . import Pause
from . import GameOver
from . import Victory
class Playing(State):
    def __init__(self, game):
        super().__init__(game)
        levelConfig=self.game.getLevelConfig()
        self.map=Map.Map(levelConfig["maze"])
        self.map.fruitsSpawn(levelConfig["fright_fruit_count"])
        self.player1=Player.PacMan(self.map,LIVES)
        self.player1.setSpeed(levelConfig["player_speed"])


        self.ghost_list=[]
        for _ in range(levelConfig["ghost_count"]):
            ghost=Ghost.Ghost(self.map)
            ghost.setSpeed(levelConfig["ghost_speed"])
            self.ghost_list.append(ghost)

        self.ui=Ui.Ui()
        self.scaredTimer=0

    def enter(self):
        print(f"第{self.game.getLevelNumber()}关")

    def HandleEvent(self, events):
        for event in events:
            if event.type==KEYDOWN:
                if event.key==K_SPACE:
                    self.game.ChangeState(Pause.Pause(self.game),True)                        #游戏中——>暂停

        keys=pygame.key.get_pressed()
        if keys[K_LEFT]:
            self.player1.change_dir(LEFT)
        elif keys[K_RIGHT]:
            self.player1.change_dir(RIGHT)
        elif keys[K_UP]:
            self.player1.change_dir(UP)
        elif keys[K_DOWN]:
            self.player1.change_dir(DOWN)

    def update(self,dt):
        #玩家更新+FrightFruit效果计时器
        eaten_fruit=self.player1.update(dt,self.ghost_list)
        if eaten_fruit and eaten_fruit.getType()==FRIGHT_FRUIT:
            self.scaredTimer=SCARED_TIME
            for ghost in self.ghost_list:
                ghost.setState(SCARED)

        if self.scaredTimer>0:
            self.scaredTimer-=dt
            if self.scaredTimer<=0:
                self.scaredTimer=0
                for ghost in self.ghost_list:
                    ghost.setState(COMMON)

        #ghost更新
        PM_grid=self.player1.getGridPos()
        for ghost in self.ghost_list:
            ghost.update(dt,PM_grid)
        
        #碰撞检测
        if self.player1.getLives()>0: 
           for ghost in self.ghost_list:
                if self.player1.getRect().colliderect(ghost.getRect()) and ghost.getState()!=SCARED:
                    self.player1.loseLife()
                    if self.player1.getLives()<=0:
                        self.game.ChangeState(GameOver.GameOver(self.game,self.player1.getScore()))               #游戏中——>死亡导致的游戏结束
                    else:
                        ghost.reSpawn()
                    break

        if  not self.map.hasFruit():
            self.game.addScore(self.player1.getScore())
            self.game.ChangeState(Victory.Victory(self.game,self.player1.getScore(),self.player1.getLives()))                            #游戏中——>胜利

    def draw(self, screen):
        screen.fill(black)

        self.map.WallDraw(screen)
        self.map.fruitsDraw(screen)
        self.player1.draw(screen)
        for ghost in self.ghost_list:
            ghost.draw(screen)
        self.ui.draw(screen,self.player1.getScore(),self.player1.getLives(),self.game.getLevelNumber(),self.game.getAllLevel())

        
