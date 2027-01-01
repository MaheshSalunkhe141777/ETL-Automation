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
                        pip install pandas openpyxl pytest pytest-html
                    )
                """
            }
        }

        stage('Run ETL Validation') {
            steps {
                bat """
                    call %VENV_DIR%\\Scripts\\activate.bat
                    if exist Reports rmdir /s /q Reports
                    mkdir Reports
                    set PYTHONPATH=%CD%
                    python Runner_2.py > Reports\\runner_2_output.log 2>&1
                    type Reports\\runner_2_output.log
                """
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'Reports/**', allowEmptyArchive: true
        }
    }
}
