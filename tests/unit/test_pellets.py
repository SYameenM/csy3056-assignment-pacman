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

def test_starting_pellet_count_is_correct():
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    assert pellets.remaining() == 2

# Boundary Test

def test_same_pellet_only_scores_once():
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    assert pellets.eat(2, 1) == PELLET_POINTS
    assert pellets.eat(2, 1) == 0


@pytest.mark.parametrize('x, y', [
    (1, 1),     # Start Tile
    (0, 0),     # Wall Tile
    (-1 , -1),  # Out Of Bounds
])
def test_position_without_pellet_gives_no_score(x, y):
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    assert pellets.eat(x, y) == 0
    assert pellets.remaining() == 2

def test_eating_last_pellet_leaves_no_pellets_remaining():
    pellets = Pellets(Maze(SMALL_LAYOUT), (1, 1))
    pellets.eat(2, 1)
    pellets.eat(3, 1)
    assert pellets.remaining() == 0

# Invalid Test

def test_maze_with_no_pellets_raises():
    with pytest.raises(ValueError):
        Pellets(Maze(['###', '#.#', '###']), (1, 1)) 

def test_missing_maze_raises():
    with pytest.raises(ValueError):
        Pellets(None, (1, 1))