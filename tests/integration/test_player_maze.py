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

def test_player_moves_multiple_spaces():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)

    for direction in ['down', 'down', 'down', 'right', 'right', 'right', 'right']: player.move(direction)

    assert (player.x, player.y) == (5, 4)

def test_player_moving_into_wall_then_into_open_space():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)

    for direction in ['down', 'left', 'down']: player.move(direction) # Left Moves Into Wall
    
    assert (player.x, player.y) == (1, 3)
