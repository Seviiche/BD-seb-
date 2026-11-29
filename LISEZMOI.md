# Le projet BD de Seb : fichiers source

Le site publié est le fichier `index.html` du dossier parent. Ce dossier sert seulement à le régénérer.

- `albums.json` : les 238 albums vérifiés (titre, n°, année, ISBN, priorité, statut, couvertures).
  Statuts : `ok` = je l'ai (grisé), `miss` = il me manque, `swap` = à remplacer (motif dans `r`), `check` = à vérifier.
- `template.html` : la mise en page du site.
- `build.py` : `python3 build.py ../index.html` reconstruit le site à partir de albums.json.
- `verifier_couvertures.py` : teste les adresses des couvertures (à relancer si des couvertures disparaissent).

Pour une mise à jour : modifier le statut dans le document « Le projet BD de Seb — ma collection »,
puis demander à Claude de régénérer index.html, et remplacer le fichier sur GitHub.
