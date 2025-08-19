pipeline {
    agent any

    stages {
        stage('Setup') {
            steps {
                echo 'Création et activation d\'un virtualenv, installation des dépendances'
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Build') {
            steps {
                echo '--- Génération du site statique ---'
                sh '''
                . venv/bin/activate
                python3 build.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo '--- Vérification de la génération du site ---'
                sh 'test -f public/index.html'
                echo 'Test réussi : index.html a bien été créé.'
            }
        }
    }
     post {
        always {
            script {
                echo 'Updating GitLab commit status...'
                // Conversion des statuts Jenkins → GitLab
                def gitlabState = ''
                switch (currentBuild.currentResult) {
                    case 'SUCCESS':
                        gitlabState = 'success'
                        break
                    case 'FAILURE':
                        gitlabState = 'failed'
                        break
                    case 'ABORTED':
                        gitlabState = 'canceled'
                        break
                    default:
                        gitlabState = 'failed'
                        break
                }
 
                updateGitlabCommitStatus name: 'jenkins-build', state: gitlabState
            }
        }
    }
}
