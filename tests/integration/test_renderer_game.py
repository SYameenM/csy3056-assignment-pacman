import pytest
import pygame
from pacman.logic.game import Game, WIN, LOSE
from pacman.logic.level import LEVEL_1, LEVEL_1_START
from pacman.ui.renderer import BLUE, YELLOW, WHITE, BLACK, RED, DARK_YELLOW, draw_game, tile_centre, window_size, hud_message
from tests.layouts import SMALL_LAYOUT

@pytest.mark.parametrize('location, expected', [
    ((0, 0), BLUE), # Wall
    ((LEVEL_1_START[0], LEVEL_1_START[1]), YELLOW), # Player
    ((2, 1), WHITE), # Pellet
])
def test_surface_is_drawn_in_the_right_place(location, expected):
    game = Game(LEVEL_1, LEVEL_1_START)
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 1)
    assert surface.get_at(tile_centre(location[0], location[1])) == pygame.Color(expected)

def test_start_tile_is_black_after_player_moves_right():
    game = Game(LEVEL_1, LEVEL_1_START)
    game.move('right')
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 1)
    assert surface.get_at(tile_centre(LEVEL_1_START[0], LEVEL_1_START[1])) == pygame.Color(BLACK)
    assert surface.get_at(tile_centre(2, 1)) == pygame.Color(YELLOW)

def test_player_between_2_tiles():
    game = Game(LEVEL_1, LEVEL_1_START)
    game.move('right')
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 0.5)
    assert surface.get_at((80, 60)) == pygame.Color(YELLOW) # Halfway Between (60, 60) - (100, 60)

def test_ghost_is_drawn_on_its_tile():
    game = Game(LEVEL_1, LEVEL_1_START, [(5, 5)])
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 1)
    assert surface.get_at(tile_centre(5, 5)) == pygame.Color(RED)

def test_ghost_between_2_tiles():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    game.move_ghosts()
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 0, 0.5)
    assert surface.get_at((120, 60)) == pygame.Color(RED) # Halfway Between (100, 60) - (140, 60)

def test_player_colour_after_being_hit():
    game = Game(SMALL_LAYOUT, (2, 1), [(3, 1)])
    for _ in range(2): game.move_ghosts() # First Move Hits Player, Second Move Goes Off The Player So They Are Visible
    surface = pygame.Surface(window_size(game.maze))
    draw_game(surface, game, LEVEL_1_START, 1, 1)
    assert surface.get_at(tile_centre(2, 1)) == pygame.Color(DARK_YELLOW)

def test_level_is_shown_while_playing():
    game = Game(SMALL_LAYOUT, (1, 1))
    assert hud_message(game, 3) == 'Level: 3'

@pytest.mark.parametrize('state, expected', [
    (WIN, 'YOU WIN!'),
    (LOSE, 'GAME OVER'),
])
def test_result_is_shown_when_level_ends(state, expected):
    game = Game(SMALL_LAYOUT, (1, 1))
    game.state = state
    assert hud_message(game, 1) == expected
