pipeline {
    agent any
    options { skipDefaultCheckout(true) }

    stages {
        stage('Checkout') { steps { checkout scm } }

        stage('Setup') { steps { bat 'python -m pip install -r requirements.txt' } }

        stage('Unit Tests') {
            steps {
                bat 'python -m pytest tests/test_package.py'
                bat 'python -m pytest tests/test_maze.py'
                bat 'python -m pytest tests/test_player.py'
            }
        }
    }
}