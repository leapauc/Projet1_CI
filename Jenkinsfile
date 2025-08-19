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
}
