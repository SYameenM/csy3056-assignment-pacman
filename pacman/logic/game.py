import logging
from pacman.logic.maze import Maze
from pacman.logic.pellets import Pellets, PELLET_POINTS
from pacman.logic.player import Player

logger = logging.getLogger(__name__)

STARTING_LIVES = 3

PLAYING =   'playing'
WIN =       'win'
LOSE =      'lose'

class Game:

    def __init__(self, layout, start):
        self.maze = Maze(layout)
        self.player = Player(start[0], start[1], self.maze)
        self.pellets = Pellets(self.maze, start)

        self.score = 0
        self.lives = STARTING_LIVES
        self.state = PLAYING

    def move(self, direction):
        if self.state != PLAYING: return # Cannot Move When Game Win Or Lose

        self.player.move(direction)
        self.score += self.pellets.eat(self.player.x, self.player.y)

        if self.pellets.remaining() <= 0:
            self.state = WIN
            logger.info('WIN: Player Won')

    def lose_life(self):
        if self.state != PLAYING: return # Cannot Lose Lives When Game Is Finished

        self.lives -= 1
        logger.info('LOST LIFE: Player Lost Life, Lives Remaining: %s', self.lives)

        if self.lives <= 0:
            self.state = LOSE
            logger.info('LOSE: Player Lost')

