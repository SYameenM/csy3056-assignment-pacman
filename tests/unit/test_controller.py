import pytest
import pygame
from pacman.controller import KEYS, choose_direction
from pacman.logic.game import Game
from pacman.logic.level import LEVEL_1, LEVEL_1_START

# Normal Test

def test_newest_held_key_is_chosen_first():
    game = Game(LEVEL_1, LEVEL_1_START)
    assert choose_direction(game, ['right', 'down']) == 'down'

def test_newest_held_key_blocked_use_next_key():
    game = Game(LEVEL_1, LEVEL_1_START)
    assert choose_direction(game, ['right', 'up']) == 'right' # LEVEL_1_START = (1, 1) = Top-Left Corner, Cannot Move Up

# Boundary Test

def test_nothing_held_means_none_direction():
    game = Game(LEVEL_1, LEVEL_1_START)
    assert choose_direction(game, []) is None

def test_holding_blocked_directions_means_none_direction():
    game = Game(LEVEL_1, LEVEL_1_START)
    assert choose_direction(game, ['up', 'left']) is None

@pytest.mark.parametrize('key, expected', [
    (pygame.K_UP,       'up'),
    (pygame.K_DOWN,     'down'),
    (pygame.K_LEFT,     'left'),
    (pygame.K_RIGHT,    'right'),
])
def test_keys_match_direction(key, expected):
    assert KEYS[key] == expected