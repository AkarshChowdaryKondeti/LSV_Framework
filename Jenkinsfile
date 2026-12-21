pipeline {
    agent any

    environment {
        BOARD_IP = '10.42.0.142'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run LSV Tests') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'rubikpi-credentials',
                        usernameVariable: 'BOARD_USER',
                        passwordVariable: 'BOARD_PASSWORD'
                    )
                ]) {
                    sh '''
                        mkdir -p reports

                        .venv/bin/python -m pytest tests/ -v \
                        --junitxml=reports/junit.xml \
                        --html=reports/report.html \
                        --self-contained-html
                    '''
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/junit.xml'

            archiveArtifacts artifacts: 'reports/*.html',
                             allowEmptyArchive: true
        }
    }
}
