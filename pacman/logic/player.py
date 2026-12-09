DIRECTIONS = { # Mapping Direction Names To Change x And y Values
    'up':       (0, -1),
    'down':     (0, 1),
    'left':     (1, 0),
    'right':    (-1, 0),
}

class Player:

    def __init__(self, x, y, maze):
        if maze.is_wall(x, y): raise ValueError(f'Player Cannot Start Inside Wall At ({x}, {y})!')

        self.x = x
        self.y = y
        self.maze = maze

    def move(self, direction):
        if direction not in DIRECTIONS: raise ValueError(f'Unknown Direction: {direction!r}') # Wraps direction in '' in case of ' '

        dx, dy = DIRECTIONS[direction]
        new_x = self.x + dx
        new_y = self.y + dy

        if new_x not in self.maze.is_wall(dx, dy) and new_y not in self.maze.is_wall(dx, dy): dx, dy = DIRECTIONS[new_x, new_y]
