import pytest
from pacman.logic.maze import Maze
from pacman.logic.pellets import Pellets, PELLET_POINTS


SMALL_LAYOUT = [
    '#####',
    '#...#',
    '#####'
]

# Normal Test

def test_eating_pellet_returns_points_and_removes_pellet():
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    assert pellets.eat(2, 1) == PELLET_POINTS
    assert pellets.remaining() == 1

# Boundary Test

def test_same_pellet_only_scores_once():
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    assert pellets.eat(2, 1) == PELLET_POINTS
    assert pellets.eat(2, 1) == 0

# Invalid Test

def test_maze_with_no_pellets_raises():
    with pytest.raises(ValueError):
        Pellets(Maze(['###', '#.#', '###']), (1, 1)) 