import pytest
from pacman.logic.maze import Maze
from pacman.logic.player import Player
from pacman.logic.pellets import Pellets, PELLET_POINTS

'''

Integration (new file: player + maze + pellets + score)

- Walking into a wall doesn't change the score

'''

VALID_LAYOUT = [ # Test Layout
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#.....#',
    '#######'
]

def test_player_eats_pellets_adds_score():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    pellets = Pellets(maze, (1, 1))
    score = 0

    for direction in ['down', 'down', 'down', 'right', 'right', 'right', 'right']: # From Top-Left To Bottom-Right
        player.move(direction)
        score += pellets.eat(player.x, player.y)

    assert score == 7 * PELLET_POINTS # 70
    assert pellets.remaining() == 9

def test_going_back_to_eaten_tiles_adds_nothing():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    pellets = Pellets(maze, (1, 1))
    score = 0

    for direction in ['down', 'down', 'down', 'up', 'up']:
        player.move(direction)
        score += pellets.eat(player.x, player.y)

    assert score == 3 * PELLET_POINTS # 30
    assert pellets.remaining() == 13

def test_moving_into_wall_does_not_change_score():
    maze = Maze(VALID_LAYOUT)
    player = Player(1, 1, maze)
    pellets = Pellets(maze, (1, 1))
    score = 0

    for direction in ['down', 'down', 'down', 'left', 'left', 'up', 'right', 'up']: # Both Lefts And 2nd Up Moves Into Wall
        player.move(direction)
        score += pellets.eat(player.x, player.y)

    assert score == 4 * PELLET_POINTS # 30
    assert pellets.remaining() == 12
