import pygame

TILE_SIZE = 40      # Pixels per tile
HUD_HEIGHT = 50     # Space under the maze for score + lives

BLACK = '#000000'
BLUE = '#0000ff'
WHITE = '#ffffff'
YELLOW = '#ffff00'

def window_size(maze): return (maze.width * TILE_SIZE, maze.height * TILE_SIZE + HUD_HEIGHT)

def tile_centre(x, y): return (x * TILE_SIZE + TILE_SIZE // 2, y * TILE_SIZE + TILE_SIZE // 2) # Converts Tile To Pixels, + Half A Tile To Get From The Corner To The Middle

def draw_maze(surface, maze):
    for y in range(maze.height): 
        for x in range(maze.width):
            if maze.is_wall(x, y): pygame.draw.rect(surface, BLUE, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            else: pygame.draw.rect(surface, BLACK, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))

def draw_pellets(surface, pellets): 
    for x, y in pellets.positions: pygame.draw.circle(surface, WHITE, tile_centre(x, y), 4)

def draw_player(surface, player): pygame.draw.circle(surface, YELLOW, tile_centre(player.x, player.y), 16)
    
def draw_game(surface, game):
    surface.fill(BLACK)
    draw_maze(surface, game.maze)
    draw_pellets(surface, game.pellets)
    draw_player(surface, game.player)