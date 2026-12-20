import logging

logger = logging.getLogger(__name__)

DIRECTIONS = { # Mapping Direction Names To Change x And y Values
    'up':       (0, -1),
    'down':     (0, 1),
    'left':     (-1, 0),
    'right':    (1, 0),
}

class Player:

    def __init__(self, x, y, maze):
        if maze.is_wall(x, y):
            logger.error('INVALID START LOCATION: Player Cannot Start Inside Wall At (%s, %s)', x, y) # %s Is A Placeholder For Values After The Message In Order
            raise ValueError(f'Player Cannot Start Inside Wall At ({x}, {y})')

        self.x = x
        self.y = y
        self.maze = maze

    def move(self, direction):
        if direction not in DIRECTIONS:
            logger.warning('INVALID DIRECTION: %s', direction)
            raise ValueError(f'Unknown Direction: {direction!r}') # Wraps direction in '' in case of ' '

        dx, dy = DIRECTIONS[direction]
        new_x = self.x + dx
        new_y = self.y + dy

        if self.maze.is_wall(new_x, new_y):
            logger.info('Move %s Blocked By Wall At (%s, %s)', direction, new_x, new_y)
            return
        
        self.x, self.y = new_x, new_y
