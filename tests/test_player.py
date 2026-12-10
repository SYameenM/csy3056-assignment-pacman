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

@pytest.mark.parametrize('start, direction, expected', [
    ((1, 1), 'up', (1, 1)),
    ((1, 4), 'down', (1, 4)),
    ((1, 1),'left', (1, 1)),
    ((1, 1),'right', (1, 1)),
])
def test_move_into_wall_stays_put(start, direction, expected):
    maze = Maze(VALID_LAYOUT)
    player = Player(start, maze)
    player.move(direction)
    assert (player.x, player.y) == expected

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