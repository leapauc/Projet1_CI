import json
import os
from jinja2 import Environment, FileSystemLoader

# Créer le dossier de sortie s'il n'existe pas
if not os.path.exists('public'):
    os.makedirs('public')

# Charger les données depuis le fichier JSON
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Configurer l'environnement Jinja2
file_loader = FileSystemLoader('.')
env = Environment(loader=file_loader)

# Charger le template
template = env.get_template('template.html')

# Rendre le template avec les données
output = template.render(data)
# Écrire le résultat dans le fichier de sortie
with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(output)

print("Site généré avec succès dans public/index.html")