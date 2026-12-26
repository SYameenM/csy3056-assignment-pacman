# Evidence Notes
This markdown file will be used to write any additional notes from evidence supplied
(Used `Markdown Preview Enhanced` extension in VS Code to view my notes, via the `Markdown Preview` section)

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
- (0, 0) swapped = (0, 0) -> `Cann`ot tell the difference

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

        if not self.maze.is_wall(new_x, new_y):
           self.x = new_x
           self.y = new_y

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

        stage('Unit Tests') {
            steps {
                bat 'tests/test_package.py'
                bat 'tests/test_maze.py'
                bat 'tests/test_player.py'
            }
        }

- An attempt was made to fix this by adding python at the beginning of the bat commands but that did not work either:

        stage('Unit Tests') {
            steps {
                bat 'python tests/test_package.py'
                bat 'python tests/test_maze.py'
                bat 'python tests/test_player.py'
            }
        }
- Jenkins output stages that there was no module named `pacman` even though there is

**Fix:**
- Added the full terminal pytest command for each test:

        stage('Unit Tests') {
            steps {
                bat 'python -m pytest tests/test_package.py'
                bat 'python -m pytest tests/test_maze.py'
                bat 'python -m pytest tests/test_player.py'
            }
        }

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

---

## 64-jenkins-build-17-build-info-wrong
**Pipeline Successful, `build-info.txt` Does Not Show All Information**:
- Inside `Build Metadata` stage, bat commands ran the following:

        steps {
            bat 'echo Build Number: %BUILD_NUMBER% > build-info.txt'
            bat 'echo Git Commit:   %GIT_COMMIT% >> build-info.txt'
            bat 'echo App Version:  %APP_VERSION% >> build-info.txt'
            bat 'echo Release Date: date /t >> build-info.txt'
            archiveArtifacts artifacts: 'build-info.txt', fingerprint: true
        }

- Output:

        Build Number: 17 
        Git Commit:    
        App Version:   
        Release Date: date /t

**Cause And Fixes:**
- Git Commit: `%GIT_COMMIT5` is provided by Jenkins's default checkout, which has been disabled via `options { skipDefaultCheckout(true) }`, so it is empty
    -  Using `bat 'git rev-parse HEAD >> build-info.txt` uses git to provide the full hashed commit, with the downside that it is on the next line
    - `bat 'git log -1 --oneline >> build-info.txt` was also added for the `Git Commit` section for extra information of the latest git commit which matches `git rev-parse HEAD`
- App Version: `%APP_VERSION%` is blank as Windows does not know what `APP_VERSION` is form the Python File
    - Using the Windows built-in function `findstr` finds `APP_VERSION` from `app_version.py`
- Release Date: `echo` runs any text following it, so `date /t` was printed and was not run
    - Windows has a built-in varaible for date and time, which is used instead: `%DATE%` & `%TIME%`

**Lessons Learnt:**
- Using rev-parse, which provides the same information as %GIT_COMMIT%
- Using `findstr` Windows built-in function to find strings that can be used in `build-info.txt`
- Using `%DATE%` and `%TIME%` Windows built-in functions to grab the date and time instead of `date /t`, since echo was used in-tandem

---

## 67 & 68 Jenkins Verify Release Local Tests
- Local tests were ran to ensure the outputs were as expected

**Passing Test:**
- `build_release.py` was unchanged and ran, which created the ZIP locally in `dist/`
- `verify_release.py` was ran, which verified the ZIP archive

**Failing Test:**
- `build_release.py` was modfied and ran, which created the ZIP locally in `dist/`, but excluded `README.md`
- `verify_release.py` was ran, which showed that the ZIP archive was invalid, and that `README.md` was in the missing list

---

## 72 - 76: Deliberate Fail Testing Jenkins
- A modification was made in `player.py` to make sure that the tests fail, so that the Jenkins build fails
- In build 21, stage `Unit Tests` failed and showed red, and teh rest of the stages were skipped (shown in stages)
- The console output shows the test assertions failing in `Unit Tests`, which skips the rest of the pipeline
- No build artifacts are made as a result

---

## 81 & 82: Adding Poll SCM To Trigger Builds
- Jenkins has an option to trigger builds after making git pushes, this is implemented and noted in Jenkins
- Tested with a small commit (adding evidence), then waiting after a few minutes, the build was created (and successful)
- The polling checks for the latest commit at intervals, so several pushes between checks are combined into 1 build instead of having 1 build per push
- Useful if multiple pushes and commits are made, like when working with a large group on the same branch / repo

---

## 83: Verifying Release Works
- The ZIP for build 24 (successful) is extracted to check if the application works outside of the working environment
- Used virtual environment (venv), installed requirements, and tested if the code ran by importing the files in the terminal
- No errors displayed meant that running this worked

---

## 85: Docker Local Build And Images Test Run
- A local docker build image was made and ran to test if it worked
- Inside the `DockerFile`, `--no-cache-dir` was added in the `pip install` to make sure that the copied download files are not kept in a hidden cache folder, as the image would have no use for them, saving space

---

## 86 & 87: Adding .dockerignore And Reducing Context
**Initial Understanding:**
- 86 showcases the transferred context being reduced compared to image 85
- Previous build showed ` => => transferring context: 45.95kB`
- New build showed `=> => transferring context: 1.73kB`

**Fix And Lesson Learnt:**
- Used `docker builder prune -f` to clear all build cache
- Removed `.dockerignore` on first build, and readded file on second build to make a fair test between differnces
- Both builds showed ` => => transferring context: 45.95kB`
- Keeping .dockerignore regardless as a safety net, such as if `COPY` command includes extra files that should not be there, helps reduce leakage

---

## 88 & 89: Local Container Testing
- A local test on the container was carried out, to make sure that the container is still there after it exits and that the output and logs are available for it
- Commands entered:

        docker run csy3056-pacman:docker-config-2
        docker ps -a
        docker logs csy3056-pacman:docker-config-2
        docker logs elated_franklin
        docker rm elated_franklin

- When creating the container, `--name <insert_name>` was forgotten, so when checking out `docker ps -a`, `elated_franklin` was the name given since a name was not provided intially
- Another container test was done with the container actually being named being `pacman-test` with the commands entered:

        docker run --name pacman-test csy3056-pacman:docker-config-2
        docker ps -a
        docker logs pacman-test
        docker rm pacman-test

---

## 90: Local Version VS Docker Container Version
- Local Python = 3.12.10
- Container Python = 3.12.16
- Versions differ due to `3.12-slim` since slim is floating tag
    - Pulls newest 3.12.x version when image is build
- Good as it receives bug / security fixes automatically while pinning to python version 3.12

---

## 95: Jenkins Build 28 Building Docker Image, Matches Local Docker Images
- Added Jenkins stages to build the image and run the container
- When building in Jenkins, the `Docker Build Image` stage showed that the image name was `csy3056-pacman:jenkins-build-28`
- Checking locally using `docker images`, the same image was viewable: `csy3056-pacman:jenkins-build-28`

---

## 100: Jenkins Build 31 Failing Due To Branch Specifier
- Swapped `Branch Specifier` to `configuration/security-gate`
- Pipeline immediately failed due to the branch not existing
- Forgot to push the branch to git, resulting in the pipeline failing immediately

---

## 103: Bandit False Positives On Tests Folder
- Using `bandit` locally on the `tests/` folder displayed 12 `low severity, high confidence issues` due to assertions being used
- Issue message:

        Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.

- This is perfectly fine, as the point of the `tests/` folder is to be tested using `pytest`; this creates a false positive so we avoid using bandit on the tests folder and use it on pacman instead
- `tests/` is not shipped either in the ZIP files. `verify_release.py` checks that `tests/` is not included in the ZIP file, so the security gate should only really check what actually gets released

---

## 104: Jenkins Build 33 With Security Gate Stage
- Added a `Security Gate` stage that installs and runs Bandit inside the `Jenkinsfile` instead of adding it to `requirements.txt`
- `requirements.txt` is used by Jenkins setup, Docker image, and the release ZIP, this keeps Bandit out of the image and out of the user's install (separates development tools from what the game needs to run)
- Pinned Bandit version to `bandit==1.9.4` so every build scans with the same version and results don't change unexpectedly

**Slightly Altered Security Gate To Reduce Strictness (Build 34):**
- Build 33 ran `bandit -r pacman` with no severity filter, so any low severity issue would fail the Security Gate stage and skip every stage after it (no image, package or archive)
- This application will use Python's `random` module (for maze generation, ghosts), which Bandit flags as `B311`, a low severity issue. Not a real risk as this isn't used for security
- If a low severity issue is identified, it will result in the security gate stage failing, skipping the rest of the pipeline and resulting in a failure
- Pacman will include some form of randomisation, which Bandit will flag up as a `low severity` issue

There is still the risk that low severity issues will no longer show in the Jenkins console, so they are reviewed by running Bandit locally without `-ll`

---

## 105: Deliberate Security Gate Failure (Builds 35 & 36, Red - Green)
- Added `pacman/logic/unsafe_shell_execution.py` with a function that runs a command using `subprocess.run(command, shell=True)` 
    - Follows Lecture 11 slide 20: "unsafe shell execution"
- Function is never called. Bandit reads the code, it does not run, which is enough to test the gate
- Checked locally first: `python -m bandit -r pacman` flagged `B602 (High severity, High confidence)` and exit code was `1`

**Jenkins Build 35 RED:**
- Unit Tests and Integration Tests passed, Security Gate failed on `B602`
- `Docker Build Image`, `Docker Container Test`, `Package Release`, `Verify Release`, `Archive Release` and `Build Metadata` were all skipped, so no image and no artifact were created
- Shows that passing tests doesn't mean the code is secure, and that the gate stops unsafe code before it is packaged or released

**Fix - Jenkins Build 36 GREEN:**
- Git Reference:

        82d5600 (HEAD -> configuration/security-gate) Removed File: unsafe_shell_execution.py

- Deleted `unsafe_shell_execution.py`, Security Gate passed again and every stage ran

Importing `subprocess` is also flagged (`B404`, `Low`) but hidden by `-ll`

---

## 106: Logging Added To Maze And Player
- Added Python `logging` to `maze.py` and `player.py`
    - Lecture 10 slide 26: Python logging as a monitoring tool
    - Details from the Python Logging HOWTO in slide 33's further reading
- Each module gets its own logger with `logging.getLogger(__name__)`, so every log line shows which file it came from
- The logic package only writes logs and never calls `basicConfig()`. When implementing the pygame UI, that will decide where logs go and how much is shown

**Log Levels Chosen:**
- `INFO`: move blocked by a wall. Normal gameplay, but worth recording
- `WARNING`: invalid direction. One input gets rejected, the game carries on
- `ERROR`: invalid start position or invalid maze layout. The level can't be set up at all
- No log on a successful move, since logging every step would bury the important lines
    - Same idea as alert fatigue, Lecture 10 slide 20

**Checked Manually In The Python Shell:**
- Set logging format to:
        
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

- Adds timestamp, level and module name
    - Similar to Lecture 10 slide 14's log example
- Moving into a wall -> `INFO` line
- Bad direction, wall start, empty maze -> `WARNING` / `ERROR` line followed by `ValueError`
- `python -m pytest -v` still showed all tests passing, since logging doesn't change behaviour

**Lessons Learnt:**
- Logging is the proper version of debug print statements (similar to Java project assignment):
    - Levels control the noise
    - Log lines can stay in the code
    - Output can go to console, in a file or `docker logs` without changing the code
- Without `basicConfig`, Python still prints `WARNING` and above as bare messages, but `INFO` only shows once the level is set to `INFO`
- Currently the Docker container runs `pytest`, which captures logs and only shows them when a test fails, so gameplay logs would show when the game itself runs

---

## 111: Jenkins Test Result Trend:
- This is a graph shown in the `csy3056-pacman` jobs page
- Displays tests passing per build
- Displays the deliberate fail made on `Build 21`, showing 1 failed test, and 43 passing

---

## 112: Jenkins Build Time Trend:
- This graphs shows the build times across all the builds in `csy3056-pacan` job
- Displays how the build times spiked at build 29, which is where Docker was integrated into the Jenkins pipeline
- Displays how build times spiked and rose at build 33, which is where the security stage was added into the Jenkins pipeline
    - This is acceptible as it thoroughly checks through the files, ensuring confidence that there are no issues present

---

## 113 & 114: Rollbacks:
- As Jenkins creates builds inside of the `csy3056-pacman` job, the older builds are accessible with their archived ZIPs which can be accessed and used
    - This applies to the older Docker images, and how containers can be created and ran to try out older versions of the application

---

## 115 - 119: `feature/pellets` Build Fails:
- Jenkins Build 42 failed due to `Unit Tests` stage failing when `pellets.py` and `test_pellets.py` were created

### 3 Bugs Were Found And Fixed:

**Stepping Into Tuple Attributes Rather Than Accessing Tuple Index:**
- Pytest spotted this issue with the error message:

        self.start = (start.x , start.y) # Player Starting Position
                      ^^^^^^^
        AttributeError: 'tuple' object has no attribute 'x'

- Accessing `start` positions required the index, which is how it was fixed:

        self.start = (start[0] , start[1]) # Player Starting Position

**`self.position` Being Defined As A Dictionary Rather Than A Set:**
- Initially `self.position` was defined as a dictionary instead of a set via:

        self.position = {}
    
- This was spotted as hovering the mouse over this in VSCode identified this as a `dict`, this was fixed by using `set()` instead hen initialising `self.position`:

        self.position = set()

**Looping Logic For Adding Pellet Positions:**
- The original looping gave the rows text rather than the positions, meaning that row would give (example) `('#...#', '.')` instead of the location values like `(2, 1)`
- The conditions would also cause issues as:
    - The first condition compares `tuple` values to a `boolean` (`maze.is_wall` returns boolean on if the given `x` and `y` is a wall or not)
    - The second condition compares if a `character` (`'.'`) is not the same as the `start tuple` (`'(2, 1)'`)

- Original Loop:

        for row in range(maze.width):
            for height in range(maze.height): 
                if (row, height) != maze.is_wall(row, height) and (row, height) != self.start: # If Path Is Not Wall Nor Starting Position
                    self.positions.add((row, height))

- Fixed Loop:

        for y in range(maze.height): 
            for x in range(maze.width):
                if not maze.is_wall(x, y) and (x, y) != self.start: # If Path Is Not Wall Nor Starting Position
                    self.positions.add((x, y))

- Using `range()` to get the index values for the `maze.height` and `maze.width`, which fixes the 2nd `if` condition
- Using `not maze.is_wall(x, y)` in the first part of the `if` condition as a comparison is not needed since it returns a `boolean` regardless

### Build 43 fail
- Build 43 failed due to Docker Desktop not being open, so the docker stage could not be carried out

---

## 122 - 123: App Version And Clearing Old ZIP Files
- Jenkins builds 47 failed at `Verify Release` stage
(Username changed to `user`)

        C:\Users\user\.jenkins\workspace\csy3056-pacman>python scripts/verify_release.py 
        Invalid pacman-1.0.0.zip: missing = ['pacman-release/pacman/logic/pellets.py'], excluded = []
        script returned exit code 1

- After finishing off `feature/pellets`, the `APP_VERSION` IN `app_version.py` was changed from `1.0.0` to `2.0.0`
    - The version should be incremented once per merged PR (feature = 1st number, fix = middle number)
    - Considered incrementing `APP_VERSION` per push and per commit too, but Jenkins only builds the latest commit in a push, so most versions would never have a ZIP
    - Pushes and commits are already tracked by the build number and commit in `build-info.txt`
    - **Lesson Learnt Here:** this issue stayed hidden until the version was changed for the first time, as every ZIP had the same name before that
- Despite having the new app version, it still found `pacman-1.0.0/zip`, which is version `1.0.0` which does not include `pellets.py`
- It was initially the case that the ZIP files would overwrite the old ZIP due to the same version name being used, as this was not updated often
- `verify_release.py` checks every ZIP in `dist/`, hence why it checked for `1.0.0`, found no `pellets.py`, and failed

**Fix:**
- Inside `build_release.py`, the following was added:

        for old_archive in output_dir.glob('pacman-*.zip'): old_archive.unlink()

- This clears the old ZIP files before making the new ZIP file in `build_release.py`
- The old ZIP files are still safe, as they are all still available in the previous builds
- This issue was not found until now due to the fact that the app version was never updated, now that features are being properly added onto the application, this was introduced now and the hidden issue was revealed

**Build 49** succeeded after making this fix
**Build 48** failed as the new branch was not pushed to Git and the branch specifier in Jenkins pointed to the branch that did not exist in GitHub
**Build 47:**
- Originally noted that Build 47 ran on `main` without the new changes, this was incorrect
- The error said `pellets.py` was missing, and Jenkins only checks for it because of the updated `required` list from `feature/pellets`, so Build 47 must have had the merged code
- The actual cause was the leftover `pacman-1.0.0.zip` in the Jenkins workspace

The dip in Test Result Trend came from **Build 46**, which ran on the older `main` (commit hash: `fd75076511a0408b3b26bb881e746fb27514ff03`) before the merge, so it had fewer tests

---

## 125 - 128: `feature/game` Build Fails:
- Jenkins Build 52 and 53 failed due to `Unit Tests` stage failing when `game.py` and `test_game.py` were created
- 3 bugs were present in `pacman/logic/game.py`:

### 3 Bugs Were Found And Fixed:

**Class Property Mismatch:**
- The initialised names were mixed up, resulting in the wrong values being stored in the properties and objects that were made
- Incorrect code:

        def __init__(self, layout, start):
            self.layout = Maze(layout)
            self.player = Player(start[0], start[1], layout)
            self.pellets = Pellets(layout, start)

            self.score = 0
            self.lives = STARTING_LIVES
            self.state = PLAYING

Fixed code:

        def __init__(self, layout, start):
            self.maze = Maze(layout)
            self.player = Player(start[0], start[1], self.maze)
            self.pellets = Pellets(self.maze, start)

            self.score = 0
            self.lives = STARTING_LIVES
            self.state = PLAYING

- `self.layout` was changed to `self.maze` to prevent confusion in entering the right arguments

**Incorrect Life Loss Logic:**
- The `lose_life(self)` function was incorrect as the initial `if` condition was wrong; this was assumed to stop when all lives were lost and the game state was already set to `LOSE` or `WIN`
- Incorrect Code:

        def lose_life(self):
            if self.state == PLAYING: return # Cannot End Game When Playing

            self.lives -= 1
            logger.info('LOST LIFE: Player Lost Life, Lives Remaining: %s', self.lives)

- Fixed Code:

        def lose_life(self):
            if self.state != PLAYING: return # Cannot Lose Lives When Game Is Finished

            self.lives -= 1
            logger.info('LOST LIFE: Player Lost Life, Lives Remaining: %s', self.lives)

**Missing Game End Logic After Losing All Lives:**
- `lose_life(self)` missed an important part of its logic which checked changed the game state to `LOSE` if there are 0 or less lives left
- This was added below:

        def lose_life(self):
            if self.state != PLAYING: return # Cannot Lose Lives When Game Is Finished

            self.lives -= 1
            logger.info('LOST LIFE: Player Lost Life, Lives Remaining: %s', self.lives)

            if self.lives <= 0:
                self.state = LOSE
                logger.info('LOSE: Player Lost')

---

## 130: Local Unit Test Fails On `test_game.py`:
- Quick local tests were conducted when adding more unit tests in `test_game.py`
- Errors identified:

**Using `game.player.move()` Instead Of `game.move()`:**
- `game.move()` had extra steps going on that used other objects, such as moving the player, eating pellets, adding score, checking game state
- `game.player.move()` only changes the player's position, without checking for the pellets, `score`, game `state`, which caused bugs as a result due to `score` not adding up, which also never changed the game `state`

**Missed Brackets On `remaining`:**
- For some reason, the method `remaining()` always leaves out the brackets even though it should be there
- This is a common occurance, where it is forgotten to add the brackets, and this issue is not present with any other method
- Went from `game.pellets.remaining` to `game.pellets.remaining()`

---

## Missing Jenkins Builds 56 And 57
- Switched the Branch Specifier back to `*/main` before merging the `feature/game` PR
- Polling then built `main` twice without the new changes, as they were still on the feature branch
- Both builds were deleted to tidy up the history, which left a gap in the build numbers

**Lessons Learnt:**
- Merge the PR first, then switch the Branch Specifier back to `*/main`
- Leave unwanted builds in Jenkins and explain them in the notes, since deleting them removes the traceability (logs, commit and archived ZIP)

---

## 141: Local Integration Test Fail On `test_renderer_game.py`:
- Test `test_player_between_2_tiles` failed as `surface.get_at()` only accepts whole numbers:

            def test_player_between_2_tiles():
                game = Game(LEVEL_1, LEVEL_1_START)
                game.move('right')
                surface = pygame.Surface(window_size(game.maze))
                draw_game(surface, game, LEVEL_1_START, 0.5)
        >       assert surface.get_at(tile_centre(1.5, 1)) == pygame.Color(YELLOW)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        E       TypeError: 'float' object cannot be interpreted as an integer

- `tile_centre(1.5, 1)` worked and returned the correct position, but as a float: `(80.0, 60)`
- `get_at()` reads the colour of a single pixel, so it needs whole numbers, even though `80.0` is the same value as `80`
- Fixed by using the exact pixel position in the assertion:

        assert surface.get_at((80, 60)) == pygame.Color(YELLOW) # Halfway Between (60, 60) - (100, 60)

- This also makes the test stronger, as the expected position no longer relies on `tile_centre()`, which is part of the code being tested

---

## 144: Jenkins Build 69 Fail:
- Build 69 failed due to Docker Desktop not being open, so the docker stage could not be carried out, similar to built 43 fail in *115 - 119: `feature/pellets` Build Fails*

---

## 146: Local Unit Test Fails On `test_game.py`:
- Adding ghost functionality in `game.py` and adding tests in `test_game.py` caused errors:

        AttributeError: 'tuple' object has no attribute 'move'
        AttributeError: 'tuple' object has no attribute 'x'

- The cause of this came from initialising all the ghosts in `Game` class, as 1 line caused 6 failures:

        def __init__(self, layout, start, ghost_starts=()):
            ...

            for x, y in ghost_starts: self.ghosts.append((x, y)) <-- (x, y) is the issue
            ...
- This was identified as a tuple, when it should have created `Ghost` objects with the start location (in `x` and `y`), along with the maze it is tied with
- Fix:

            for x, y in ghost_starts: self.ghosts.append(Ghost(x, y, self.maze))

- A test fail was also present for `test_invincibility_stops_second_hit_until_it_runs_out` and `test_2_ghosts_on_player_loses_1_life`, as the layout given for them would have caused the tests to pass / fail for the wrong reasons
- This was fixed by switching to an impossible maze layout where the player and ghosts are stuck in the same tile

---

## 147: Local Pygame Test Crash In `renderer.py`:

- Adding the invincibility colour to `draw_player()` caused this error:

        AttributeError: 'Player' object has no attribute 'invincible'

- This was confusing, as the line in `draw_player()` said `game.invincible`, not `player.invincible`
- The cause was not in `draw_player()`, but in `draw_game()`, where it gets called:

        def draw_player(surface, game, old, progress): <-- Changed to take game
        draw_player(surface, game.player, old, progress) <-- Still passed in player

- Python matches these values by position, not by name, so the player was passed in and then called `game` inside the function
- Fix:

        draw_player(surface, game, old, progress)

- Lesson: when changing what a function takes in, also check every place that calls it

---

## 150 - 151: Jenkins Build 79 Fail In `feature/levels`:

- Build 79 failed on the Unit Tests stage, with 3 failed tests in `test_level_manager.py`, all with the same type of error:

        AttributeError: 'NoneType' object has no attribute 'state'
        AttributeError: 'NoneType' object has no attribute 'score'
        AttributeError: 'NoneType' object has no attribute 'maze'

- The cause was 1 line in `advance()`, which moves the player to the next level:

        def advance(self):
            if self.game.state == WIN:
                ...
                self.game = self.start_level(level, score, lives) <-- self.game is the issue

- `start_level()` already sets `self.game` itself and does not return anything, so it gives back `None`, which then replaced the new game
- Fix:

        self.start_level(level)

- This was hiding 2 more problems, which only showed after fixing the first one:

**Defect in the code:** 
- Score and lives were not passed into the next level, so every win reset them to the defaults (`assert 0 == 50`)
- Fixed by passing in the current score and lives:

        self.start_level(level, score, lives)

**Mistake in the test:** 
- The level 5 to level 6 test `test_winning_level_5_goes_to_level_6_with_level_1_layout` compared a `Maze` object with a list, and used `LEVELS[1][0]` (level 2) instead of `LEVELS[0][0]` (level 1)
- Fixed by comparing `manager.game.maze.layout` with `LEVELS[0][0]`

`test_using_advance_while_playing_changes_nothing` passed, but did not prove much, as it checked for level 1, 0 score and 3 lives, which is also what a full reset gives. Changed to use different values, so an accidental reset would now fail the test

**Lesson Learnt:** 1 error can hide others, so fix 1 at a time and run the tests again after each fix

---

---



























---

Bottom Line To Make Viewing The MD Preview Easier