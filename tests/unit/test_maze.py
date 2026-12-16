import pytest
from pacman.logic.maze import Maze

VALID_LAYOUT = [ # Test Layout
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#######'
]

# Normal Test

def test_open_tile_is_not_wall():
    maze = Maze(VALID_LAYOUT)
    assert maze.is_wall(1, 1) is False

def test_tile_is_wall():
    maze = Maze(VALID_LAYOUT)
    assert maze.is_wall(2, 2) is True

def test_maze_size_matches_layout():
    maze = Maze(VALID_LAYOUT)
    assert maze.width == 7
    assert maze.height == 5

 # Boundary Test

def test_off_grid_counts_as_wall():
    maze = Maze(VALID_LAYOUT)
    assert maze.is_wall(-1, 0) is True

@pytest.mark.parametrize('x, y, expected', [
    # Top Left
    (0, 0, True),
    (0, 1, True),
    (1, 0, True),
    (1, -1, False),
    (-1, 1, False),
    (-1, -1, False),
    # Top Right
    (6, 0, True),
    (6, 1, True),
    (5, 0, True),
    (6, -1, False),
    (7, 1, False),
    (7, -1, False),
    # Bottom Left
    (0, 4, True),
    (0, 3, True),
    (1, 4, True),
    (1, 5, False),
    (-1, 4, False),
    (-1, 5, False),
    # Bottom Right
    (6, 4, True),
    (6, 3, True),
    (5, 4, True),
    (6, 5, False),
    (7, 4, False),
    (7, 5, False),
])
def test_maze_in_bounds(x, y, expected):
    maze = Maze(VALID_LAYOUT)
    assert maze.in_bounds(x, y) == expected

def test_is_wall_uses_row_then_column():
    '''
    **Checks for swapped x and y values**\n
    Layout = List of rows, so it must be read as layout[y][x] (Pick row first, then column)\n
    (2, 1) picked because swapped values give different answers:
    - layout[1][2] = '#' = Wall (Correct)
    - layout[2][1] = '.' = Path (Bugged Output)\n
    **If x and y is swapped, this test fails**
    '''
    maze = Maze(VALID_LAYOUT)
    assert maze.is_wall(2, 1) is True

# Invalid Test

def test_empty_layout_raises():
    with pytest.raises(ValueError):
        Maze([])

def test_invalid_layout_raises():   # Maze Would Look Like This:
    with pytest.raises(ValueError): #       '###'
        Maze(['###', '##'])         #       '##'

def test_invalid_character_raises():
    with pytest.raises(ValueError):
        Maze(['###', '#0#', '###'])
