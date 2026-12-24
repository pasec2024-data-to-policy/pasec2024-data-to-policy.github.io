# Ressources de l'atelier PASEC2024

https://pasec2024-data-to-policy.github.io/

Le site suit le programme de la formation :

| Page | Contenu |
|---|---|
| `index.html` | Accueil : par où commencer, programme en un coup d'œil, connexion lente, à propos des chiffres |
| `apprendre-r.html` | Apprendre et pratiquer R (accès permanent) |
| `ecampus.html` | Phase 1 : les 4 jalons et les 5 séquences de l'E-Campus |
| `dakar.html` | Phase 2 : la note de politique et les 5 journées de l'atelier |
| `documents.html` | Catalogue complet par type, avec recherche |

Les fichiers sont dans `docs/` (PDF et Word), `diaporamas/` (HTML autonomes) et `scripts/` (ZIP et R).

## Mettre à jour

Les pages et `site.css` sont produits par `outils/construire_site.py` : ne pas les modifier à la main.
Pour ajouter une ressource, déposer le fichier, l'inscrire dans le script (`res(...)`, puis dans une séquence), et lancer :

```
python outils/construire_site.py
```

Le script s'arrête si un lien est cassé ou si un fichier de `docs/`, `diaporamas/` ou `scripts/` n'est relié à aucune page.

Pour refaire les fichiers eux-mêmes, à partir des dépôts sources voisins :

```
python outils/regenerer_documents.py      # documents Word et PDF de docs/ (Word doit être installé)
python outils/construire_archives.py      # archives ZIP de scripts/
```

Aucune micro-donnée PASEC, aucun dictionnaire et aucun corrigé de TP ou d'exercice ne doivent être déposés dans ce dépôt. Seule exception : le corrigé des neuf items du cours 1, dont les items sont déjà rendus publics par le PASEC.
