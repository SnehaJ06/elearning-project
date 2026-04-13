pipeline {
    agent any

    stages {
        stage('Clone') {
            steps {
                git 'https://github.com/SnehaJ06/elearning-project.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t elearning-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker run -d -p 5000:5000 elearning-app'
            }
        }
    }
}