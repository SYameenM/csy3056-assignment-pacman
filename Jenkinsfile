pipeline {
    agent any
    options { skipDefaultCheckout(true) }

    stages {
        stage('Checkout') { steps { checkout scm } }

        stage('Setup') { steps { bat 'python -m pip install -r requirements.txt' } }

        stage('Validate Application') {
            steps {
                bat 'tests/test_package.py'
                bat 'tests/test_maze.py'
                bat 'tests/test_player.py'
            }
        }
    }
}