import logging
from pacman.logic.game import Game, STARTING_LIVES, WIN, LOSE
from pacman.logic.level import LEVELS

logger = logging.getLogger(__name__)

class LevelManager:

    def __init__(self):
        # self.game = Game(LEVELS[0][0], LEVELS[0][1], LEVELS[0][2])
        self.start_level(1)

    def start_level(self, number, score=0, lives=STARTING_LIVES):
        layout, start, ghost_starts = LEVELS[(number - 1) % len(LEVELS)] # Loops Back To First Layout After The Last
        self.level = number
        self.game = Game(layout, start, ghost_starts, score, lives)
        logger.info('LEVEL STARTED: Level %s', number)

    def advance(self): # Call When Enter Key Is Pressed
        if self.game.state == WIN:
            level = self.level + 1
            self.game = self.start_level(level)
        elif self.game.state == LOSE: self.start_level(1)