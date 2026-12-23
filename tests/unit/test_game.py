import pytest
from pacman.logic.game import Game, STARTING_LIVES, PLAYING, WIN, LOSE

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

# Boundary Test

def test_losing_last_life_ends_game():
    game = Game(SMALL_LAYOUT, (1, 1))
    for _ in range(STARTING_LIVES): game.lose_life()
    assert game.lives == 0
    assert game.state == LOSE

# Invalid Test

def test_start_inside_wall_raises():
    with pytest.raises(ValueError):
        Game(SMALL_LAYOUT, (0, 0))