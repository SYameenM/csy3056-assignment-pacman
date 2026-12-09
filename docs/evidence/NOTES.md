# Evidence Notes
This markdown file will be used to write any additional notes from evidence supplied

## 11-pytest-tile-is-wall-test-fail
**Test Function `test_tile_is_wall` failed:**
- Test expected `(3, 3)` to be a wall but it is a path
- Bug was in the test, not the code
        
**Lesson:**
- Failing test does not always = code is wrong
- Check the expected value against the requirements / layout



## 12-pytest-is-wall-uses-row-then-column-fail
**Test Function `test_is_wall_uses_row_then_column` failed:**
- `is_wall(2, 1)` returned False (path) instead of True (Wall)

**Cause:**
- In `maze.py`, it had `self.layout[x][y]` instead of `self.layout[y][x]`
- The layout is a list of rows, so the row (y) must come first

Other tests missed this as they used tiles that give the same answer both ways, so bug was hidden:
- (0, 0) swapped = (0, 0) -> Cannot tell the difference

**Fix:**
- Changed to `self.layout[y][x]`

**Evidence**
- 13-pytest-maze-tests-pass.png

# Note For Me: Commit Often PLS!!!!