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

        stage('Package Release') { steps { bat 'python scripts/build_release.py %BUILD_NUMBER%' } }

        stage('Archive Release') { steps { archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true } }
    }
}