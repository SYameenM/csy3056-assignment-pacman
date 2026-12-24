from pacman.logic.level import LEVEL_1, LEVEL_1_START
from pacman.logic.maze import Maze
from pacman.logic.pellets import Pellets
from pacman.logic.player import DIRECTIONS

IMPOSSIBLE_LAYOUT = [ # Pellets At (3, 3), (4, 2) Cannot Be Reached
    '######',
    '#...##',
    '#.##.#',
    '#.#.##',
    '######',
]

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

def test_every_pellet_is_reachable():
    maze = Maze(LEVEL_1)
    pellets = Pellets(maze, LEVEL_1_START)
    unreachable = pellets.positions - reachable_tiles(maze, LEVEL_1_START)
    assert unreachable == set() # Empty Set

def test_unreachable_pellets_are_detected():
    maze = Maze(IMPOSSIBLE_LAYOUT)
    pellets = Pellets(maze, (1, 1))
    unreachable = pellets.positions - reachable_tiles(maze, (1, 1))

    assert unreachable != set() # Not An Empty Set
    assert unreachable == {(3, 3), (4, 2)} # Pellets That Cannot Be Reached

def test_start_tile_is_not_wall():
    maze = Maze(LEVEL_1)
    assert maze.is_wall(LEVEL_1_START[0], LEVEL_1_START[1]) is False