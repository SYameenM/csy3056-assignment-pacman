import logging
import pygame
from pacman.logic.game import Game
from pacman.logic.level import LEVEL_1, LEVEL_1_START
from pacman.ui.renderer import draw_game, window_size

FPS = 60

def main():

    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s %(message)s')
    pygame.init()

    game = Game(LEVEL_1, LEVEL_1_START)
    screen = pygame.display.set_mode(window_size(game.maze))
    pygame.display.set_caption('Pac-Man')
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get(): # Everything Event That Happened On Last Frame
            if event.type == pygame.QUIT: # Click X To Close Window And End Application
                running = False

        draw_game(screen, game)
        pygame.display.flip() # Display What Was Just Drawn On Screen
        clock.tick(FPS) # 60 Frames Per Second

    pygame.quit()

if __name__ == '__main__':
    main()