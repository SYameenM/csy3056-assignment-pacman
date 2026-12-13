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
