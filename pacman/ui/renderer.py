import pygame
from pacman.logic.game import WIN, LOSE

pygame.font.init()
FONT = pygame.font.Font(None, 32) # Default Pygame Font

TILE_SIZE = 40      # Pixels per tile
HUD_HEIGHT = 50     # Space under the maze for score + lives

BLACK = '#000000'
BLUE = '#0000ff'
WHITE = '#ffffff'
YELLOW = '#ffff00'
DARK_YELLOW = "#888800"
RED = "#ff0000"

def window_size(maze): return (maze.width * TILE_SIZE, maze.height * TILE_SIZE + HUD_HEIGHT)

def tile_centre(x, y): return (x * TILE_SIZE + TILE_SIZE // 2, y * TILE_SIZE + TILE_SIZE // 2) # Converts Tile To Pixels, + Half A Tile To Get From The Corner To The Middle

def draw_maze(surface, maze):
    for y in range(maze.height): 
        for x in range(maze.width):
            if maze.is_wall(x, y): pygame.draw.rect(surface, BLUE, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            else: pygame.draw.rect(surface, BLACK, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))

def draw_pellets(surface, pellets): 
    for x, y in pellets.positions: pygame.draw.circle(surface, WHITE, tile_centre(x, y), 4)

def slide(old, new, progress): # Position Part-Way Between 2 Tiles
    old_x, old_y = tile_centre(old[0], old[1])
    new_x, new_y = tile_centre(new[0], new[1])

    x = old_x + (new_x - old_x) * progress
    y = old_y + (new_y - old_y) * progress
    return (x, y)

def draw_player(surface, game, old, progress):
    colour = DARK_YELLOW if game.invincible > 0 else YELLOW # Shows When You're Safe
    x, y = slide(old, (game.player.x, game.player.y), progress)
    pygame.draw.circle(surface, colour, (x, y), 16)

def draw_ghosts(surface, ghosts, progress):
    for ghost in ghosts:
        x, y = slide(ghost.old, (ghost.x, ghost.y), progress)
        pygame.draw.circle(surface, RED, (x, y), 16)

def draw_game(surface, game, old, progress, ghost_progress=1, level=1):
    surface.fill(BLACK)
    draw_maze(surface, game.maze)
    draw_pellets(surface, game.pellets)
    draw_player(surface, game, old, progress)
    draw_ghosts(surface, game.ghosts, ghost_progress)
    draw_hud(surface, game, level)

def draw_text(surface, text, centre):
    image = FONT.render(text, True, WHITE) 
    surface.blit(image, image.get_rect(center=centre)) # Centers Text

def draw_hud(surface, game, level=1):
    width, height = window_size(game.maze)
    y = height - HUD_HEIGHT // 2 # Center Of HUD_HEIGHT

    draw_text(surface, f'Score: {game.score}', (80, y))
    draw_text(surface, f'Lives: {game.lives}', (width - 80, y))

    draw_text(surface, hud_message(game, level), (width // 2, y))

def hud_message(game, level):
    if game.state == WIN: return 'YOU WIN!'
    elif game.state == LOSE: return 'GAME OVER'
    else: return f'Level: {level}'