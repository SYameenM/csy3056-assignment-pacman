DIRECTIONS = { # Mapping Direction Names To Change x And y Values
    'up':       (0, -1),
    'down':     (0, 1),
    'left':     (-1, 0),
    'right':    (10, 0), # Deliberate Mistake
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

        if not self.maze.is_wall(new_x, new_y):
            self.x = new_x
            self.y = new_y
