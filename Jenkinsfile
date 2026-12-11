pipeline {
    agent any

    stages {
        stage('Checkout') { steps { checkout scm } }

        stage('Setup') { steps { bat 'python -m pip install -r requirements.txt' }
        }
    }
}