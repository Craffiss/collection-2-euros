# Ma collection de pièces de 2 €

Site qui répertorie ma collection de pièces de 2 € (communes et commémoratives), leur état, leur histoire, les pièces manquantes et leur tirage.

Site : https://craffiss.github.io/collection-2-euros/

## Ajouter ou modifier une pièce

1. Mettre la photo dans `img/` (webp).
2. Modifier `coins.json` (ma collection) ou `catalogue.json` (toutes les pièces existantes).
3. Lancer `python3 generer.py`, qui vérifie les données et régénère `data.js`, le seul fichier lu par le site.

`etat` est une note subjective : 1 très usée, 2 usée, 3 normale, 4 bon état, 5 neuve.
