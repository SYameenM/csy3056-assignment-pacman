pipeline {
    agent any
    options { skipDefaultCheckout(true) }

    stages {
        stage('Checkout') { steps { checkout scm } }

        stage('Setup') { steps { bat 'python -m pip install -r requirements.txt' } }

        stage('Unit Tests') {
            steps { bat 'python -m pytest -v tests/unit --junitxml=reports/unit.xml' }
            post { always { junit 'reports/unit.xml' } }
        }

        stage('Integration Tests') {
            steps { bat 'python -m pytest -v tests/integration --junitxml=reports/integration.xml' }
            post { always { junit 'reports/integration.xml' } }
        }

        stage('Security Gate') { 
            steps {
                bat 'python -m pip install bandit==1.9.4'
                bat 'python -m bandit -r pacman -ll'
            }
        }

        stage('Docker Build Image') { steps { bat 'docker build -t csy3056-pacman:jenkins-build-%BUILD_NUMBER% .' } }
        
        stage('Docker Container Test') { steps { bat 'docker run --rm csy3056-pacman:jenkins-build-%BUILD_NUMBER%' } }

        stage('Package Release') { steps { bat 'python scripts/build_release.py' } }

        stage('Verify Release') { steps { bat 'python scripts/verify_release.py' } }

        stage('Archive Release') { steps { archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true } }
    
        stage('Build Metadata') {
            steps {
                bat 'echo Build Number: %BUILD_NUMBER% > build-info.txt'
                bat 'findstr APP_VERSION app_version.py >> build-info.txt'
                bat 'echo Release Date: %DATE% >> build-info.txt'
                bat 'echo Git Commit: >> build-info.txt'
                bat 'git rev-parse HEAD >> build-info.txt'
                bat 'git log -1 --oneline >> build-info.txt'
                archiveArtifacts artifacts: 'build-info.txt', fingerprint: true
            }
        }
    }
}