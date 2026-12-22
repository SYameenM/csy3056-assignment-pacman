# Build A Versioned Release ZIP OF the Pac-Man Logic Package
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys

# Root File Location And App Version
ROOT = Path(__file__).resolve().parents[1] 
sys.path.insert(0, str(ROOT))
from app_version import APP_VERSION

# Specifically Files In Root
root_files = [ROOT / filename for filename in ( 'app_version.py', 'requirements.txt', 'README.md' )]

# Check For Missing Files In Root
missing = [str(file.relative_to(ROOT)) for file in root_files if not file.is_file()]
if missing:
    raise SystemExit(f'Package Failed. Missing Files: {", ".join(missing)}')

# Grabs All Pac-Man Files Automa, Excludes __pycache__
package_files = [file for file in (ROOT / 'pacman').rglob('*') if file.is_file() and '__pycache__' not in file.parts]

# Creating ZIP And dist/
output_dir = ROOT / 'dist'
output_dir.mkdir(exist_ok=True)

# Removes Old ZIPs Left Over From Previous Builds
for old_archive in output_dir.glob('pacman-*.zip'): old_archive.unlink()

archive = output_dir / f'pacman-{APP_VERSION}.zip'

with ZipFile(archive, 'w', ZIP_DEFLATED) as zip_file:
    for file in root_files + package_files:
        zip_file.write(file, f'pacman-release/{file.relative_to(ROOT).as_posix()}')

print(f'Created Release Artifact: {archive.relative_to(ROOT)}')
