import pytest
from pacman.logic.maze import Maze
from pacman.logic.player import Player

VALID_LAYOUT = [ # Test Layout
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#.....#',
    '#######'
]

# Normal Test

@pytest.mark.parametrize('direction, expected', [
    ('up', (3, 2)),
    ('down', (3, 4)),
    ('left', (2, 3)),
    ('right', (4, 3)),
])
def test_move_direction_into_open_tile(direction, expected):
    maze = Maze(VALID_LAYOUT)
    player = Player(3, 3, maze)
    player.move(direction)
    assert (player.x, player.y) == expected

# Boundary Test

@pytest.mark.parametrize('start, direction', [
    ((1, 1), 'up'),
    ((1, 4), 'down'),
    ((1, 1),'left'),
    ((1, 1),'right'),
])
def test_move_into_wall_stays_put(start, direction):
    maze = Maze(VALID_LAYOUT)
    player = Player(start[0], start[1], maze)
    player.move(direction)
    assert (player.x, player.y) == start

# Invalid Test

def test_unknown_direction_raises():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    with pytest.raises(ValueError):
        player.move('forward')

def test_starting_in_wall_raises():
    maze = Maze(VALID_LAYOUT)
    with pytest.raises(ValueError):
        Player(0, 0, maze)

def test_starting_out_of_bounds_raises():
    maze = Maze(VALID_LAYOUT)
    with pytest.raises(ValueError):
        Player(10, 10, maze)