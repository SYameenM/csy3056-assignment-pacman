WALL = '#' # Cannot Go Through Walls
PATH = '.' # May Also Be Used For Points
VALID_TILES = { WALL, PATH }

class Maze:

    def __init__(self, layout):
        if not layout: raise ValueError('Maze Layout Cannot Be Empty!')

        width = len(layout[0])
        if width == 0: raise ValueError('Maze Rows Cannot Be Empty!')

        for row in layout:
            if len(row) != width: raise ValueError('All Maze Rows Must Be The Same Length!')
            for tile in row: 
                if tile not in VALID_TILES: raise ValueError(f'Unknown Maze Tile: {tile!r}') # Wraps tile in '' in case of ' '

        self.layout = layout
        self.width = width
        self.height = len(layout)

    def in_bounds(self, x, y): return 0 <= x < self.width and 0 <= y < self.height

    def is_wall(self, x, y):
        if not self.in_bounds(x, y): return True
        return self.layout[y][x] == WALL
