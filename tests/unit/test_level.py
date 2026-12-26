import pytest
from pacman.logic.level import LEVELS
from pacman.logic.maze import Maze
from pacman.logic.pellets import Pellets
from pacman.logic.player import DIRECTIONS
from tests.layouts import IMPOSSIBLE_LAYOUT

def reachable_tiles(maze, start): # Helper Function, Loops Through Maze Layout To Return Reachable Tiles
    reached = {start}
    to_check = [start]

    while to_check:
        x, y = to_check.pop()
        for dx, dy in DIRECTIONS.values():
            new_x = x + dx
            new_y = y + dy

            if not maze.is_wall(new_x, new_y) and (new_x, new_y) not in reached:
                reached.add((new_x, new_y))
                to_check.append((new_x, new_y))

    return reached

@pytest.mark.parametrize('layout, start, _', LEVELS)
def test_every_pellet_is_reachable(layout, start, _):
    maze = Maze(layout)
    pellets = Pellets(maze, start)
    unreachable = pellets.positions - reachable_tiles(maze, start)
    assert unreachable == set() # Empty Set

def test_unreachable_pellets_are_detected():
    maze = Maze(IMPOSSIBLE_LAYOUT)
    pellets = Pellets(maze, (1, 1))
    unreachable = pellets.positions - reachable_tiles(maze, (1, 1))

    assert unreachable != set() # Not An Empty Set
    assert unreachable == {(3, 3), (4, 2)} # Pellets That Cannot Be Reached

@pytest.mark.parametrize('layout, start, _', LEVELS)
def test_start_tile_is_not_wall(layout, start, _):
    maze = Maze(layout)
    assert maze.is_wall(start[0], start[1]) is False

@pytest.mark.parametrize('layout, start, ghost_starts', LEVELS)
def test_ghosts_start_on_path_away_from_player(layout, start, ghost_starts):
    maze = Maze(layout)

    for x, y in ghost_starts:
        assert not maze.is_wall(x, y) # Starts On A Path
        assert (x, y) != start # Does not Start On The Player

@pytest.mark.parametrize('layout, _start, _ghost_starts', LEVELS)
def test_maze_sizes_are_11x11_only(layout, _start, _ghost_starts):
    maze = Maze(layout)
    assert maze.width == 11 and maze.height == 11
