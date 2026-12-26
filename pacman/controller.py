import logging
import pygame
from pacman.logic.game import PLAYING
from pacman.logic.level_manager import LevelManager
from pacman.logic.player import DIRECTIONS
from pacman.ui.renderer import draw_game, window_size

MOVE_DELAY = 5 # Frames Between Each Move, Lower = Faster
GHOST_DELAY = 15 # Frames Per Ghost Step, Lower = Faster (Also Changes How Long INVINCIBILITY_STEPS Lasts)
FPS = 60

KEYS = {
    pygame.K_UP:    'up',
    pygame.K_DOWN:  'down',
    pygame.K_LEFT:  'left',
    pygame.K_RIGHT: 'right',
}

def can_move(game, direction):
    if direction == None: return False # No Key Pressed

    dx, dy = DIRECTIONS[direction]
    new_x, new_y = dx + game.player.x, dy + game.player.y

    return not game.maze.is_wall(new_x, new_y)
    
def choose_direction(game, held):
    for direction in reversed(held): # Newest Key Press First
        if can_move(game, direction): return direction
        
    return None # Nothing Held, Or Blocked

def main():

    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s %(message)s')
    pygame.init()

    manager = LevelManager()
    game = manager.game
    screen = pygame.display.set_mode(window_size(game.maze))
    pygame.display.set_caption('Pac-Man')
    clock = pygame.time.Clock()
    held = [] # Held Key Inputs
    frames = 0
    ghost_frames = 0
    old = (game.player.x, game.player.y) # Old Player Position

    running = True
    while running:
        for event in pygame.event.get(): # Everything Event That Happened On Last Frame
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE): running = False # Click X Or Backspace To Close Window And End Application

            # Key Presses
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN and game.state != PLAYING: # Press Enter To Continue After Game Ends
                manager.advance()
                game = manager.game
                old = (game.player.x, game.player.y)
                frames = 0
                ghost_frames = 0

            elif event.type == pygame.KEYDOWN and event.key in KEYS: held.append(KEYS[event.key])
            elif event.type == pygame.KEYUP and event.key in KEYS and KEYS[event.key] in held: held.remove(KEYS[event.key])

        frames += 1
        if frames >= MOVE_DELAY:
            direction = choose_direction(game, held)
            if direction is not None:
                frames = 0
                old = (game.player.x, game.player.y)
                game.move(direction)

        ghost_frames += 1
        if ghost_frames >= GHOST_DELAY and game.state == PLAYING:
            ghost_frames = 0
            game.move_ghosts()

        progress = min(frames / MOVE_DELAY, 1) # 0 = Old Tile, 1 = New Tile
        ghost_progress = min(ghost_frames / GHOST_DELAY, 1)
        draw_game(screen, game, old, progress, ghost_progress, manager.level)
        pygame.display.flip() # Display What Was Just Drawn On Screen
        clock.tick(FPS) # 60 Frames Per Second

    pygame.quit()

if __name__ == '__main__':
    main()