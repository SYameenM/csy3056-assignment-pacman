# Verify The Release Package Before Archiving
from pathlib import Path
from zipfile import ZipFile

# Grabs Zipped Files
ROOT = Path(__file__).resolve().parents[1]
archives = sorted((ROOT / 'dist').glob('pacman-*.zip'))
if not archives:
    raise SystemExit('No Release ZIP Found')

required = { # List Of Required Files Needed In All Archived ZIPs
    'pacman-release/README.md',
    'pacman-release/requirements.txt',
    'pacman-release/app_version.py',

    'pacman-release/pacman/__init__.py',
    'pacman-release/pacman/controller.py',

    'pacman-release/pacman/logic/__init__.py',
    'pacman-release/pacman/logic/game.py',
    'pacman-release/pacman/logic/ghost.py',
    'pacman-release/pacman/logic/level_manager.py',
    'pacman-release/pacman/logic/level.py',
    'pacman-release/pacman/logic/maze.py',
    'pacman-release/pacman/logic/pellets.py',
    'pacman-release/pacman/logic/player.py',
    
    'pacman-release/pacman/ui/__init__.py',
    'pacman-release/pacman/ui/renderer.py',
}

# Matches All Archived Files With Required Files, Flags Missing Or Excluded Files
for archive in archives:
    with ZipFile(archive) as item:
        names = set(item.namelist())

    missing = required - names # Empty If All Required Files Are Present
    excluded = {name for name in names if # Identifies Excluded Files That Should Not Be There
        '__pycache__'   in name or 
        '/docs/'        in name or
        '/scripts/'     in name or
        '/tests/'       in name or
        '/venv/'        in name or
        '/.git/'        in name
    }

    if missing or excluded:
        raise SystemExit(f'Invalid {archive.name}: missing = {sorted(missing)}, excluded = {sorted(excluded)}')
    
    print(f'Verified Archive: {archive.name}')
