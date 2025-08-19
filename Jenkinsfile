pipeline {
    agent {
        docker {
            image 'python:3.9'
        }
    }

    stages {
        stage('Vérifier Python') {
            steps {
                sh 'which python3 || echo "Python3 non trouvé"'
                sh 'python3 --version || echo "Erreur version Python3"'
            }
        }
        stage('Build') {
            steps {
                echo '--- Génération du site statique ---'
                sh 'python3 build.py'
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
}
