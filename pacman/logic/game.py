import logging
from pacman.logic.maze import Maze
from pacman.logic.pellets import Pellets
from pacman.logic.player import Player
from pacman.logic.ghost import Ghost

logger = logging.getLogger(__name__)

STARTING_LIVES = 3
INVINCIBILITY_STEPS = 6 # Ghost Steps The player Is Safe For After Getting Hit

PLAYING =   'playing'
WIN =       'win'
LOSE =      'lose'

class Game:

    def __init__(self, layout, start, ghost_starts=(), score=0, lives=STARTING_LIVES): # Ghosts Defaults To No Ghosts
        self.maze = Maze(layout)
        self.player = Player(start[0], start[1], self.maze)
        self.pellets = Pellets(self.maze, start)
        self.ghosts = []

        for x, y in ghost_starts: self.ghosts.append(Ghost(x, y, self.maze))
        self.invincible = 0 # Ghost Steps Until Player Can Be Hit Again
        self.score = score
        self.lives = lives
        self.state = PLAYING

    def move(self, direction):
        if self.state != PLAYING: return # Cannot Move When Game Win Or Lose

        self.player.move(direction)
        self.score += self.pellets.eat(self.player.x, self.player.y)

        if self.pellets.remaining() <= 0:
            self.state = WIN
            logger.info('WIN: Player Won')

        self.check_ghosts()

    def lose_life(self):
        if self.state != PLAYING: return # Cannot Lose Lives When Game Is Finished

        self.lives -= 1
        logger.info('LOST LIFE: Player Lost Life, Lives Remaining: %s', self.lives)

        if self.lives <= 0:
            self.state = LOSE
            logger.info('LOSE: Player Lost')

    def move_ghosts(self):
        if self.state != PLAYING: return # Cannot Move Ghosts If Game Is Finished

        if self.invincible > 0: self.invincible -= 1

        for ghost in self.ghosts:
            ghost.move()
            self.check_ghosts()

    def check_ghosts(self):
        if self.state != PLAYING or self.invincible != 0: return # Cannot Damage Player If Player Not Playing Or Invincible

        for ghost in self.ghosts:
            if (ghost.x, ghost.y) == (self.player.x, self.player.y): # Hit Player
                self.lose_life()
                self.invincible = INVINCIBILITY_STEPS
                return # Can Only Be Hit Once Before Invincible

