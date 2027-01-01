pipeline {
    agent any

    triggers{
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Git checkout') {
            steps {
                git branch: 'main',
                    url: "https://github.com/Amarbiradar107/QA_frame_work_automation.git"
            }
        }
    stage('setup ') {
            steps {
                bat 'pip install -r ./requirements.txt'
            }
        }
    stage('tests') {
            steps {

                bat 'pytest --env=qa --browser=chrome'
            }
        }
    }
    post{

        always{
            allure([
                results: [[path: 'reports/allure-results']]
            ])
            publishHTML(target: [
                allowMissing: false,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'Python Automation Report'
            ])

            junit(
                testResults: 'reports/results.xml',
                allowEmptyResults: true
            )
        }
        success{
            echo 'Automation success'
        }
        failure{
            echo 'Automation failure'
        }

    }
}
