# Les quatre branches

## Lecteur web

Ouvrir `docs/index.html`, puis choisir sur l’appareil une édition HTML autonome ou son fichier JSON. Le lecteur extrait les données sans exécuter le code du fichier choisi. Il ne fait aucun envoi et n’utilise pas de stockage persistant. Les liens vers les archives et les cartes sont externes et facultatifs. Pour des données sensibles, utiliser une copie locale de confiance.

Après modification du modèle, lancer `python3 pages.py` pour régénérer le lecteur sans données. Si GitHub Pages est disponible, sélectionner la branche `main` et le dossier `/docs`. Le lecteur peut être public. Ne jamais déposer un atlas rempli ni de dossiers privés dans Git.

## Édition autonome hors ligne

Ce répertoire contient uniquement le modèle de visualisation. Conserver le JSON, les dossiers d'archives, les médias et la page générée en dehors du dépôt, même privé. Pas de service de tuiles, de télémétrie ni de chargement distant automatique.

`python3 build.py /chemin/prive/atlas.json /chemin/prive/atlas.html` (Python 3 et Node pour le contrôle syntaxique). Ouvrir le fichier dans le navigateur. Les numéros suivent la convention 1 pour la racine, 2n et 2n+1 pour ses ascendants. Les numéros sont des places, pas des identifiants de personnes uniques. Le champ `risk` contient les numéros à vérifier sur le trajet vers la racine. `people` est un dictionnaire indexé par place : `name`, `risk`, `info` [dates, notes, lieux], `facts` [{preuve, source, nature}], `refs` [[titre, URL]], `places` [noms]. `day` est la date d'édition, `coords` associe à chaque lieu [longitude, latitude, URL], `rings` contient les contours simplifiés Natural Earth, `photo` est une pièce facultative en JPEG base64 et `documentPerson` sa place de référence. Carte régionale centrée sur la France. Contrôler le cadrage en cas d’extension. Le titre et le texte du document facultatif sont propres à cette édition et doivent provenir du fichier privé.