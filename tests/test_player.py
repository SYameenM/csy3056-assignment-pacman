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

def test_player_moves_multiple_spaces():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    player.move('down')
    player.move('down')
    player.move('down')
    player.move('right')
    player.move('right')
    player.move('right')
    player.move('right')
    assert (player.x, player.y) == (5, 4)

def test_player_moving_into_wall_then_into_open_space():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    player.move('down')
    player.move('left') # Moves Into Wall
    player.move('down')
    assert (player.x, player.y) == (1, 3)


# Boundary Test

@pytest.mark.parametrize('start, direction, expected', [
    ((1, 1), 'up', (1, 1)),
    ((1, 4), 'down', (1, 4)),
    ((1, 1),'left', (1, 1)),
    ((1, 1),'right', (1, 1)),
])
def test_move_into_wall_stays_put(start, direction, expected):
    maze = Maze(VALID_LAYOUT)
    player = Player(start[0], start[1], maze)
    player.move(direction)
    assert (player.x, player.y) == expected

# Invalid Test

def test_unknown_direction_raises():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    with pytest.raises(ValueError):
        player.move('forward')

def test_starting_in_wall_raises():
    maze = Maze(VALID_LAYOUT)
    with pytest.raises(ValueError):
        player = Player(0, 0, maze)

def test_starting_out_of_bounds_raises():
    maze = Maze(VALID_LAYOUT)
    with pytest.raises(ValueError):
        player = Player(10, 10, maze)