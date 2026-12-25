import random
import pytest
from pacman.logic.ghost import Ghost
from pacman.logic.level import LEVEL_1
from pacman.logic.maze import Maze

SMALL_LAYOUT = [
    '#####',
    '#...#',
    '#####'
]

IMPOSSIBLE_LAYOUT = [
    '######',
    '#...##',
    '#.##.#',
    '#.#.##',
    '######',
]

# Normal Test

def test_ghost_keeps_going_forward():
    ghost = Ghost(1, 1, Maze(SMALL_LAYOUT))
    for _ in range(2): ghost.move()
    assert (ghost.x, ghost.y) == (3, 1)

# Boundary Test

def test_ghost_turns_around_at_dead_end():
    ghost = Ghost(1, 1, Maze(SMALL_LAYOUT))
    for _ in range(3): ghost.move()
    assert (ghost.x, ghost.y) == (2, 1)

def test_open_directions_at_corner():
    ghost = Ghost(1, 1, Maze(LEVEL_1))
    assert set(ghost.open_directions()) == {'down', 'right'}

def test_open_directions_at_4_way_junction():
    ghost = Ghost(5, 5, Maze(LEVEL_1)) # 4 Directions For Ghost To Go
    assert set(ghost.open_directions()) == {'up', 'down', 'left', 'right'}

def test_ghost_boxed_in_stays_put():
    ghost = Ghost(4, 2, Maze(IMPOSSIBLE_LAYOUT))
    for _ in range(4): ghost.move()
    assert (ghost.x, ghost.y) == (4, 2)
    assert set(ghost.open_directions()) == set()

def test_ghost_never_in_wall_after_1000_moves():
    random.seed(1) # Fixed Randomness
    maze = Maze(LEVEL_1)
    ghost = Ghost(5, 5, maze)
    for _ in range(1000): 
        ghost.move()
        assert not maze.is_wall(ghost.x, ghost.y) # Checked After Every Move
    
# Invalid Test

def test_ghost_start_inside_wall_raises():
    with pytest.raises(ValueError):
        Ghost(0, 0, Maze(SMALL_LAYOUT))