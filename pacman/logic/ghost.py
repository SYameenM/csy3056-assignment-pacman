import logging
import random
from pacman.logic.player import DIRECTIONS

logger = logging.getLogger(__name__)

OPPOSITES = { # Each Direction Mapped To Its Reverse
    'up':       'down',
    'down':     'up',
    'left':     'right',
    'right':    'left',
}

class Ghost:

    def __init__(self, x, y, maze):
        if maze.is_wall(x, y):
            logger.error('INVALID START LOCATION: Ghost Cannot Start Inside Wall At (%s, %s)', x, y)
            raise ValueError(f'Ghost Cannot Start Inside Wall At ({x}, {y})')
        
        self.x = x
        self.y = y
        self.maze = maze
        self.direction = None # Randomised Movement
        self.old = (x, y)

    def open_directions(self): # Lists Open Directions Available
        options = []

        for name, (dx, dy) in DIRECTIONS.items():
            new_x = self.x + dx
            new_y = self.y + dy

            if not self.maze.is_wall(new_x, new_y): options.append((name))

        return options

    def move(self):
        self.old = (self.x, self.y)

        options = self.open_directions()
        if not options: return # Stuck, Boxed In

        reverse = OPPOSITES.get(self.direction) # None On First Move
        forward_options = []
        for name in options: 
            if name != reverse: forward_options.append(name) # Every Direction Except Backwards

        if not forward_options: forward_options = options # Dead End, Only Way Out Is Backwards
        
        self.direction = random.choice(forward_options)
        dx, dy = DIRECTIONS[self.direction]
        self.x, self.y = self.x + dx, self.y + dy
