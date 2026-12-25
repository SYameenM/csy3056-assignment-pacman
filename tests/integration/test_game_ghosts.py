from pacman.logic.game import Game, STARTING_LIVES, PLAYING, WIN, LOSE, INVINCIBILITY_STEPS
from pacman.logic.pellets import PELLET_POINTS

SMALL_LAYOUT = [
    '#####',
    '#...#',
    '#####'
]

IMPOSSIBLE_LAYOUT = [
    '#####',
    '#.#.#',
    '#####'
]

def test_ghost_hit_keeps_score_and_pellets():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    game.move('right')
    game.move_ghosts() # Ghost Walks Into Player

    assert game.state == PLAYING
    assert game.lives == STARTING_LIVES - 1
    assert game.score == 1 * PELLET_POINTS
    assert game.pellets.remaining() == 1
    assert (game.player.x, game.player.y) == (2, 1)

def test_player_win_after_ghost_hit():
    game = Game(SMALL_LAYOUT, (1, 1), [(3, 1)])
    game.move('right')
    game.move_ghosts() # Ghost Walks Into Player
    game.move('right')

    assert game.state == WIN
    assert game.lives == STARTING_LIVES - 1
    assert game.score == 2 * PELLET_POINTS
    assert game.pellets.remaining() == 0
    assert (game.player.x, game.player.y) == (3, 1)

def test_player_lose_from_ghosts_only():
    game = Game(IMPOSSIBLE_LAYOUT, (1, 1), [(1, 1)])
    steps_to_lose = 1 + (STARTING_LIVES - 1) * INVINCIBILITY_STEPS # First Hit Is Instant, Rest Wait For Invincibility

    for _ in range(steps_to_lose - 1): game.move_ghosts()
    assert game.state == PLAYING # 1 Step Before Losing
    assert game.lives == 1

    game.move_ghosts()
    assert game.state == LOSE
    assert game.lives == 0