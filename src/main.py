from settings import *
import Player
import Map
import Ui
import Ghost
pygame.init()
screen=pygame.display.set_mode((screenWidth,screenHeight))
pygame.display.set_caption("Pac Man")

map=Map.Map(MAZE_DATA)
map.fruitsSpawn()
player1=Player.PacMan(map,LIVES)


ghost_list=[]
for _ in range(G_COUNT):
    ghost=Ghost.Ghost(map)
    ghost_list.append(ghost)

ui=Ui.Ui()
while True:
    pygame.time.Clock().tick(screenFPS)
    dt=pygame.time.Clock().tick(screenFPS)/1000.0
    for event in pygame.event.get():
        if event.type==QUIT:
            sys.exit()

    keys=pygame.key.get_pressed()
    if keys[K_ESCAPE]:
        sys.exit()
    elif keys[K_LEFT]:
        player1.change_dir(LEFT)
    elif keys[K_RIGHT]:
        player1.change_dir(RIGHT)
    elif keys[K_UP]:
        player1.change_dir(UP)
    elif keys[K_DOWN]:
        player1.change_dir(DOWN)
    #更新
    player1.update(dt,ghost_list)
    PM_grid=player1.getGridPos()
    for ghost in ghost_list:
        ghost.update(dt,PM_grid)

    #碰撞检测
    if player1.getLives()>0: 
           for ghost in ghost_list:
                if player1.getRect().colliderect(ghost.getRect()):
                    player1.loseLife()
                    ghost.reSpawn()
                    break
    
    #绘制
    screen.fill(black)

    map.WallDraw(screen)
    map.fruitsDraw(screen)
    player1.draw(screen)
    for ghost in ghost_list:
        ghost.draw(screen)
    ui.draw(screen,player1.getScore(),player1.getLives())

    pygame.display.update()