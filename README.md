# CSY3056 Assignment 1 - Pac-Man-style game (DevOps Pipeline)
**By Syed YAMEEN Mahdi - 24811956**

A Pac-Man-style arcade game in Python, built to demonstrate a CI/CD workflow: GitHub Feature Branches + Pull Requests, Pytest, Jenkins and Docker.

---

## Structure
File Structure:

        csy3056-assignment-pacman/
        ├── pacman/
        │   ├── logic/                  # Game Rules, Pure Python, No Pygame (The Tested Component)
        │   │   ├── game.py             # Ties Everything Together: Score, Lives, Win / Lose
        │   │   ├── ghost.py            # Ghost Generation And Movement
        │   │   ├── level_manager.py    # Chooses Levels Based On Game States
        │   │   ├── level.py            # Maze Layouts And Start Positions
        │   │   ├── maze.py             # Walls And Maze Validation
        │   │   ├── pellets.py          # Pellet Positions And Points
        │   │   └── player.py           # Player Movement And Wall Collision
        │   ├── ui/
        │   │   └── renderer.py         # Draws The Game With Pygame
        │   └── controller.py           # Key Presses And Game Loop, Run This To Play
        ├── tests/
        │   ├── unit/                   # One Component At A Time
        │   ├── integration/            # Components Working Together
        │   └── layouts.py              # Test Layouts
        ├── scripts/
        │   ├── build_release.py        # Packages The Release ZIP
        │   └── verify_release.py       # Checks The ZIP Before It Is Archived
        ├── docs/evidence/              # Screenshots And Notes
        ├── app_version.py              # Release Version
        ├── Dockerfile                  # Runs The Tests In A Container
        ├── Jenkinsfile                 # CI/CD Pipeline Stages
        ├── requirements.txt            # Dependencies
        └── README.md

---

## Setup
Requires Python 3.12. Run the following in the project folder (Windows PowerShell):

        python -m venv venv
        venv\Scripts\Activate.ps1
        python -m pip install -r requirements.txt

---

## Run Game
In Windows PowerShell (in the project folder):

        python -m pacman.controller

**Controls:**
- Hold the arrow keys to move, release to stop
- Enter / Return advances level after a win, resets from level 1 after a loss
- Backspace closes the game

**Goal:** Eat every pellet to win, avoid ghosts to not lose

---

## Run Tests
Tests are only in the repository, not in the release ZIP (run all in Windows Powershell)

        python -m pytest -v

To run them in Docker:

        docker build -t csy3056-pacman .
        docker run --rm csy3056-pacman
