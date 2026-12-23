from pacman.logic.game import Game, STARTING_LIVES, PLAYING, WIN, LOSE
from pacman.logic.pellets import PELLET_POINTS

VALID_LAYOUT = [ # Test Layout
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#.....#',
    '#######'
]

# Split Maze Route To Allow Events To Happen Between Gameplay Loop

CLEAR_MAZE_ROUTE_1 = [
    'down', 'down', 'down',
    'right', 'right', 'right', 'right',
]

CLEAR_MAZE_ROUTE_2 = [
    'up', 'up', 'up',
    'left', 'left',
    'down', 'down',
    'left',
    'right', 'right',
]

def test_clearing_maze_wins_game():
    game = Game(VALID_LAYOUT, (1, 1))
    
    for direction in CLEAR_MAZE_ROUTE_1: game.move(direction)
    game.lose_life()
    for direction in CLEAR_MAZE_ROUTE_2: game.move(direction)

    assert game.state == WIN
    assert game.score == 16 * PELLET_POINTS
    assert game.lives == STARTING_LIVES - 1
    assert game.pellets.remaining() == 0

def test_losing_all_lives_ends_game():
    game = Game(VALID_LAYOUT, (1, 1))
    
    for direction in CLEAR_MAZE_ROUTE_1: game.move(direction)
    game.lose_life()
    for direction in ['up', 'up', 'up']: game.move(direction)
    for _ in range(STARTING_LIVES - 1): game.lose_life()
    
    assert game.state == LOSE
    assert game.score == 10 * PELLET_POINTS
    assert game.lives == 0
    assert game.pellets.remaining() == 6

def test_losing_life_keeps_progress():
    game = Game(VALID_LAYOUT, (1, 1))
        
    for direction in CLEAR_MAZE_ROUTE_1: game.move(direction)
    game.lose_life()

    assert game.state == PLAYING
    assert game.score == 7 * PELLET_POINTS
    assert game.lives == STARTING_LIVES - 1
    assert game.pellets.remaining() == 9
    assert (game.player.x, game.player.y) == (5, 4)

def test_winning_on_last_life():
    game = Game(VALID_LAYOUT, (1, 1))

    for _ in range(STARTING_LIVES - 1): game.lose_life()
    for direction in CLEAR_MAZE_ROUTE_1: game.move(direction)
    for direction in CLEAR_MAZE_ROUTE_2: game.move(direction)

    assert game.state == WIN
    assert game.score == 16 * PELLET_POINTS
    assert game.lives == 1
    assert game.pellets.remaining() == 0
