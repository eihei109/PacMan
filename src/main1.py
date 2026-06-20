import pygame
import os

if __package__ in (None, ""):
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src import Game
    from src.states.Menu import Menu
else:
    from . import Game
    from .states.Menu import Menu

if __name__ =="__main__":
    pygame.init()
    game=Game.Game()
    game.ChangeState(Menu(game))
    game.run()
