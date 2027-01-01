pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '15'))
    }

    environment {
        REPO_URL = 'https://github.com/MaheshSalunkhe141777/ETL-Automation.git'
        BRANCH   = 'feature/panda-pipeline'
        VENV_DIR = '.venv'
    }

    stages {
        stage('Checkout Branch') {
            steps {
                git branch: "${BRANCH}", url: "${REPO_URL}"
            }
        }

                stage('Setup Environment') {
            steps {
                bat """
                    if not exist %VENV_DIR% python -m venv %VENV_DIR%
                    call %VENV_DIR%\\Scripts\\activate.bat
                    python -m pip install --upgrade pip
                    if exist requirements.txt (
                        pip install -r requirements.txt
                    ) else (
                        pip install pandas openpyxl pytest pytest-html pyodbc
                    )
                """
            }
        }


        stage('Run ETL Validation') {
            steps {
                bat """
                    call %VENV_DIR%\\Scripts\\activate.bat
                    if not exist Reports mkdir Reports
                    set PYTHONPATH=%CD%
                    pytest Tests --junitxml=Reports/results.xml --html=Reports/report.html --self-contained-html
                """
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'Reports/results.xml'
            archiveArtifacts artifacts: 'Reports/**', allowEmptyArchive: true
        }
    }
}
