# Evidence Notes
This markdown file will be used to write any additional notes from evidence supplied

---

## 11-pytest-tile-is-wall-test-fail
**Test Function `test_tile_is_wall` Failed:**
- Test expected `(3, 3)` to be a wall but it is a path
- Bug was in the test, not the code

**Lesson:**
- Failing test does not always = code is wrong
- Check the expected value against the requirements / layout

---

## 12-pytest-is-wall-uses-row-then-column-fail
**Test Function `test_is_wall_uses_row_then_column` Failed:**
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

---

## 17-pytest-player-tests-fail
**Test Function `test_move_right_into_open_tile` & `test_move_into_wall_stays_put` Failed:**
- Both errors mentioned `TypeError: argument of type 'bool' is not iterable`

**Cause:**
- In player.py, it had:
    `if new_x not in self.maze.is_wall(dx, dy) and new_y not in self.maze.is_wall(dx, dy):`
    `   dx, dy = DIRECTIONS[new_x, new_y]`

- Using `in` / `not in` was a mistake, as `maze.is_wall(x, y)` returns a bool output, not values for x and y
- Passing in `dx, dy` was a mistake, as they are the change in direction, and not the new direction
- Updating the wrong information with `dx, dy = DIRECTIONS[new_x, new_y]`; this would not work as `DIRECTIONS` only accepts `up`, `down`, `left`, and `right`

**Fix:**
- Checking if the new position for `maze.is_wall(x, y)` is not a wall and setting the player position to the new values with:
        `if not self.maze.is_wall(new_x, new_y):`
        `   self.x = new_x`
        `   self.y = new_y`

**Evidence**
- 17-pytest-player-tests-fail-2.png
- Another fail occured on `test_move_right_into_open_tile` (explained in next section)

---

## 18-pytest-player-tests-fail-2
**Test Function `test_move_right_into_open_tile` Failed:**
- Error showed that the player did not move at all, staying at `(3, 1)` instead of going `right` to `(4, 1)`

**Cause:**
- The player stayed at `(3, 1)` because it was actually moving left into a wall
- Used -vv (terminal recommended to use this as full output was truncated) and showed that the `x` index remained the same instead of incrementing

**Fix**
- Swapped `left` and `right` values in `DIRECTIONS`, matching the direction the player is actually going in

**Evidence**:
- 19-pytest-player-tests-pass-1.png

---

## 20-pytest-player-tests-fail-3
**Test Function `test_move_into_wall_stays_put` Failed:**
- There were 2 versions of this test, and the newer version was overridden by the original version, which hid the test
- Initialising a `Player` object required 3 arguments, only 2 was provided

**Cause:**
- `player = Player(start, maze)`
- 3 arguments are expected, starting x position and starting y position
- `start` contained the tuple that held the 2 values, but it was identified as 1 arguement instead of 2

**Fix:**
- Called the specified index value in start to fill out all arguements
- `player = Player(start[0], start[1], maze)`

**Lesson Learnt:**
- Checking if the test function already exists, as the old version overridded the new test function
- Making sure to satisfy all arguments needed for object methods

---

## 31-jenkins-build-7-stages & 34-jenkins-build-8-stages
**Pipeline Failed At `Validate Application` (Now Named `Unit Tests`):**
- The `Validate Application` stage steps tried running the test files without a command:
    - `stage('Unit Tests') {`
      `     steps {`
      `         bat 'tests/test_package.py'`
      `         bat 'tests/test_maze.py'`
      `         bat 'tests/test_player.py'`
      `     }`
      `}`

- An attempt was made to fix this by adding python at the beginning of the bat commands but that did not work either:
    - `stage('Unit Tests') {`
      `     steps {`
      `         bat 'python tests/test_package.py'`
      `         bat 'python tests/test_maze.py'`
      `         bat 'python tests/test_player.py'`
      `     }`
      `}`
- Jenkins output stages that there was no module named `pacman` even though there is

**Fix:**
- Added the full terminal pytest command for each test:
    - `stage('Unit Tests') {`
      `     steps {`
      `         bat 'python -m pytest tests/test_package.py'`
      `         bat 'python -m pytest tests/test_maze.py'`
      `         bat 'python -m pytest tests/test_player.py'`
      `     }`
      `}`

**Lessons Learnt:**
- Remembering that bat runs Windows cmd so it should follow the same commands entered when testing the files in the terminal in Jenkins too
- Thought that it was simplified, so the Unit Testing stage was rushed and completed incorrectly

---

## 40-jenkins-build-10-stages
**Pipeline Failed At `Unit Tests`:**
- A change was made that restructured the test file locations, splitting up unit tests and integration tests, and Jenkinsfile was not updated to follow the correct location

**Fix:**
- Fixed pytest file locations to match the new location

---

## 56-jenkins-build-15-console-output
**Jenkinsfile Had A Start-Up Error:**
- Jenkins `Archive Release` stage was not properly syntaxed and written, therefore breaking the build and pipeline
- `steps {}` was missing for the `Archive Release` stage, so to fix this, it was added in