import pytest
from pacman.logic.game import Game, STARTING_LIVES, PLAYING, WIN, LOSE
from pacman.logic.pellets import PELLET_POINTS

SMALL_LAYOUT = [
    '#####',
    '#...#',
    '#####'
]

# Normal Test

def test_losing_a_life_removes_one_life():
    game = Game(SMALL_LAYOUT, (1, 1))
    game.lose_life()
    assert game.lives == STARTING_LIVES - 1
    assert game.state == PLAYING

def test_new_game_starts_correctly():
    game = Game(SMALL_LAYOUT, (1, 1))
    assert game.lives == STARTING_LIVES
    assert game.state == PLAYING
    assert game.score == 0

def test_moving_into_pellet_adds_score():
    game = Game(SMALL_LAYOUT, (1, 1))
    game.move('right')
    assert game.score == 1 * PELLET_POINTS

# Boundary Test

def test_losing_last_life_ends_game():
    game = Game(SMALL_LAYOUT, (1, 1))
    for _ in range(STARTING_LIVES): game.lose_life()
    assert game.lives == 0
    assert game.state == LOSE

def test_one_pellet_left_still_playing_state():
    game = Game(SMALL_LAYOUT, (1, 1))
    game.move('right')
    assert game.pellets.remaining() == 1
    assert game.state == PLAYING

def test_last_pellet_eaten_game_state_win():
    game = Game(SMALL_LAYOUT, (1, 1))
    for direction in ['right', 'right']: game.move(direction)
    assert game.state == WIN
    assert game.pellets.remaining() == 0

def test_one_life_left_still_playing_state():
    game = Game(SMALL_LAYOUT, (1, 1))
    for _ in range(STARTING_LIVES - 1): game.lose_life()
    assert game.lives == 1
    assert game.state == PLAYING

# Invalid Test

def test_start_inside_wall_raises():
    with pytest.raises(ValueError):
        Game(SMALL_LAYOUT, (0, 0))

def test_moving_after_win_changes_nothing():
    game = Game(SMALL_LAYOUT, (1, 1))
    for direction in ['right', 'right', 'left']: game.move(direction) # Game Wins After Moving Right Twice
    assert game.score == 2 * PELLET_POINTS
    assert (game.player.x, game.player.y) == (3, 1)

def test_moving_after_loss():
    game = Game(SMALL_LAYOUT, (1, 1))
    for _ in range(STARTING_LIVES): game.lose_life()
    game.move('right')
    assert game.score == 0
    assert (game.player.x, game.player.y) == (1, 1)

def test_losing_life_after_loss():
    game = Game(SMALL_LAYOUT, (1, 1))
    for _ in range(STARTING_LIVES): game.lose_life()
    game.lose_life()
    assert game.lives == 0
    assert game.state == LOSE

def test_losing_life_after_winning():
    game = Game(SMALL_LAYOUT, (1, 1))
    for direction in ['right', 'right']: game.move(direction) # Game Win
    game.lose_life()
    assert game.lives == STARTING_LIVES
    assert game.state == WIN

