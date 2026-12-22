import logging

logger = logging.getLogger(__name__)

PELLET_POINTS = 10

class Pellets:

    def __init__(self, maze, start): # No Pellet On Start
        if not maze:
            logger.error('MISSING MAZE: Pellets Cannot Spawn Without Maze')
            raise ValueError('Pellets Must Be Within Maze')

        self.maze = maze
        self.start = (start.x , start.y) # Player Starting Position
        self.positions = {} # Stores In Location Of All Pellets

        for row in maze.layout:
            for tile in row: 
                if tile != '#' and tile != self.start: # If Path Is Not Wall Nor Starting Position
                    self.positions.add((row, tile))

        if len(self.positions) == 0:
            logger.error('NO PELLETS: Maze Has No Pellets, Guarantees Win')
            raise ValueError('Maze Has No Pellets')

    def remaining(self): return len(self.positions)

    def eat(self, x, y):
        if (x, y) not in self.positions: return 0

        self.positions.remove((x, y))
        logger.info('Player Eat Pellet At (%s, %s)', x, y)
        return PELLET_POINTS
