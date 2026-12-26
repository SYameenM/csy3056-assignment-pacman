import pytest
from pacman.logic.game import Game, STARTING_LIVES, PLAYING, WIN, LOSE, INVINCIBILITY_STEPS
from pacman.logic.pellets import PELLET_POINTS
from tests.layouts import SMALL_LAYOUT, SEALED_LAYOUT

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

def test_ghost_moving_into_player_loses_life():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    for _ in range(2): game.move_ghosts()
    assert game.lives == STARTING_LIVES - 1

def test_player_walks_into_ghost_loses_1_life():
    game = Game(SMALL_LAYOUT, (1, 1), [(2, 1)])
    game.move('right')
    assert game.lives == STARTING_LIVES - 1

def test_different_score_and_lives_work_as_intended():
    game = Game(SMALL_LAYOUT, (1, 1), score=50, lives=5)

    assert game.score == 50
    assert game.lives == 5

    game.lose_life()
    game.move('right')

    assert game.score == 50 + 1 * PELLET_POINTS
    assert game.lives == 4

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

def test_invincibility_stops_second_hit_until_it_runs_out():
    game = Game(SEALED_LAYOUT, (1, 1), [(1, 1)]) # Player And Ghost Start On Same Tile
    game.move_ghosts() # First Hit
    for _ in range(INVINCIBILITY_STEPS - 1): game.move_ghosts()
    assert game.lives == STARTING_LIVES - 1 # Still Invincible
    game.move_ghosts()
    assert game.lives == STARTING_LIVES - 2 # Ran Out Of Invincibility, Hit Again

def test_2_ghosts_on_player_loses_1_life():
    game = Game(SEALED_LAYOUT, (1, 1), [(1, 1), (1, 1)]) # 2 Ghosts And Player Start On Same Tile
    game.move_ghosts()
    assert game.lives == STARTING_LIVES - 1

def test_eating_last_pellet_on_tile_with_ghost_wins_with_no_lives_lost():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    for direction in ['right', 'right']: game.move(direction)
    assert game.lives == STARTING_LIVES
    assert game.state == WIN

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

def test_ghosts_do_not_move_after_loss():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    for _ in range(STARTING_LIVES): game.lose_life()
    game.move_ghosts()
    assert (game.ghosts[0].x, game.ghosts[0].y) == (3, 1)
