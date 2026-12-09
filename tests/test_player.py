import pytest
from pacman.logic.maze import Maze
from pacman.logic.player import Player

VALID_LAYOUT = [ # Test Layout
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#######'
]

# Normal Test

def test_move_right_into_open_tile():
    maze = Maze(VALID_LAYOUT)
    player = Player(3, 1, maze)
    player.move('right')
    assert (player.x, player.y) == (4, 1)

# Boundary Test

def test_move_into_wall_stays_put():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    player.move('up')
    assert (player.x, player.y) == (1, 1)

# Invalid Test

def test_unknown_direction_raises():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    with pytest.raises(ValueError):
        player.move('forward')