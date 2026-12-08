# CSY3056 Assignment 1 - Pac-Man-style game (DevOps Pipeline)
By Syed YAMEEN Mahdi - 24811956

A Pac-Man-style arcade game in Python, built to demonstrate a CI/CD workflow: GitHub Feature Branches + Pull Requests, Pytest, Jenkins and Docker.

## Structure
- pacman/logic/     = Game logic, pure Python, no pygame (this is the tested component)
- pacman/ui/        = Pygame layer (passes input)
- tests/            = Pytest tests
- docs/evidence/    = Screenshots and notes for the report

## Run tests
Run the following to test:
    python -m venv venv
    venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python -m pytest