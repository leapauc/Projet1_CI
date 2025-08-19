# #1

## Pitch pour l'étudiant

Et si chaque fois que vous ajoutiez un lien vers votre nouveau projet sur GitHub ou un article
que vous avez écrit, votre page de portfolio personnelle se mettait à jour automatiquement en
quelques minutes ?

Dans ce projet, nous n’allons pas simplement apprendre la CI/CD, nous allons la construire
pour nous-mêmes. Nous allons créer LinkHub, un générateur de page personnelle (type "link-inbio") simple mais puissant. Le défi ? Orchestrer un ballet technologique entre GitLab et Jenkins

pour que la mise à jour de votre contenu (un simple fichier texte) déclenche une chaîne d’assemblage automatisée, testée et déployée sur le web via GitLab Pages.
À la fin de cette formation, vous n’aurez pas seulement des compétences, vous aurez un
produit concret et déployé qui démontre ces compétences.

# #2

## Objectifs techniques

- Application : Créer un générateur de site statique en Python qui transforme un fichier
  de données JSON en une page web HTML.
- Intégration Continue (CI) : Valider automatiquement chaque modification du code ou
  des données en construisant et en testant l’application.
- Déploiement Continu (CD) : Déployer automatiquement la nouvelle version du site
  sur GitLab Pages uniquement lorsque les modifications sont fusionnées sur la branche
  principale.
- Orchestration Hybride : Faire collaborer GitLab (pour le code source et le déploiement)
  et Jenkins (pour une étape de validation externe) via des webhooks.

# #3

## Prérequis Techniques

Avant de commencer, assurez-vous d’avoir les outils suivants installés sur votre machine :

- Git
- Docker et Docker Compose
- Python 3.8+ et pip
- Un éditeur de code (ex : VS Code)
- Un compte GitLab (gitlab.com ou une instance privée)

# #4 Step 1

## 4.2.1

Creation of Dockerfile to get jenkins and python

```
docker build -t jenkins-python .
docker run -d -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home --name jenkins-python jenkins-python
```

## 4.2.7

Due to PEP 668, using pip install directly outside of a virtual environment (venv) is now prevented to avoid breaking the system Python. Debian and Ubuntu have implemented this restriction.

Therefore, the following code needs to be modified from:

```
echo "--- Installation des dépendances Python ---"
pip install -r requirements.txt
```

to

```
echo "--- Setting up Python virtual environment ---"
python3 -m venv venv

echo "--- Activating virtual environment ---"
. venv/bin/activate

echo "--- Installing Python dependencies ---"
pip install -r requirements.txt
```

# #5 Step 2

Just follow the instruction in the .pdf document

# #6 Step 3

To test the site, we need to create a index.html file.

# #7 Step 4

Just follow the instruction in the .pdf document.

# #8 Step 5

Just follow the instruction in the .pdf document.

# #9 Step 6

I had this in the json file:

```
    {
      "title": "Mon Profil APEC",
      "url": "#"
    }
```

# RESULT

![WebSite](image.png)
