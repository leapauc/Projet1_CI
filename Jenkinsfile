pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo '--- Génération du site statique ---'
                sh 'python build.py'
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
