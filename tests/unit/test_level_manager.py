import pytest
from pacman.logic.game import Game, STARTING_LIVES, WIN, LOSE, PLAYING
from pacman.logic.level import LEVELS
from tests.layouts import SMALL_LAYOUT
from pacman.logic.level_manager import LevelManager

# Normal Test

def test_winning_moves_to_next_level():
    manager = LevelManager()
    manager.game.state = WIN
    manager.advance()

    assert manager.level == 2
    assert manager.game.state == PLAYING

def test_score_and_lives_carry_over_next_level_after_winning():
    manager = LevelManager()
    # game = Game(SMALL_LAYOUT, (1, 1), score=50, lives=5)
    manager.game.score = 50
    manager.game.lives = 5
    manager.game.state = WIN
    manager.advance()
    
    assert manager.level == 2
    assert manager.game.score == 50
    assert manager.game.lives == 5

def test_score_and_lives_reset_after_losing():
    manager = LevelManager()
    manager.game.score = 50
    manager.game.lives = 5
    manager.game.state = LOSE
    manager.advance()

    assert manager.level == 1
    assert manager.game.score == 0
    assert manager.game.lives == STARTING_LIVES

# Boundary Test

def test_winning_level_5_goes_to_level_6_with_level_1_layout():
    manager = LevelManager()
    manager.level = 5
    manager.game.maze = LEVELS[4][0]
    manager.game.state = WIN
    manager.advance()

    assert manager.level == 6
    assert manager.game.maze == LEVELS[1][0]

# Invalid Test

def test_using_advance_while_playing_changes_nothing():
    manager = LevelManager()
    manager.game.state = PLAYING
    manager.advance()

    assert manager.level == 1
    assert manager.game.score == 0
    assert manager.game.lives == STARTING_LIVES