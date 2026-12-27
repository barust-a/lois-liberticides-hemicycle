# Lois liberticides et controversées sous Macron

Ce site montre, loi par loi, qui a voté quoi et quand à l'Assemblée nationale, siège par siège, avec les critiques, les réponses des défenseurs et les sources.

**Voir le site : https://loisliberticideshemicycle.balubalu.fr**

Il contient deux listes de 20 lois :

- **Liberticides** : classées et notées sur 20, selon cinq critères notés de 0 à 4.
- **Controversées** : ni notées ni classées, rangées par date.

« Liberticide » est un jugement, pas une catégorie juridique. Chaque fiche dit donc qui formule la critique et ce que répondent les défenseurs du texte.

## Construire le site

Il faut seulement Python 3, sans rien installer d'autre :

```
python3 site/build.py
```

Le script écrit la page `site/public/index.html`, à ouvrir dans un navigateur, et les fichiers de `donnees/`. Il s'arrête si la somme des votes par groupe ne correspond pas au total officiel d'un scrutin.

## Contenu du dépôt

- `site/` : code, textes et votes du site
- `donnees/` : données des 40 lois en JSON, générées par `site/build.py`
- `maquette/` : design du site, sur ordinateur et sur téléphone ; `site/build.py` en tire la page
- `archive/` : page d'origine du 23 décembre 2026
- `CLAUDE.md` : décisions de design, règles de contenu et suite prévue

## Signaler une erreur ou proposer une correction

Ouvrez une [issue](https://github.com/barust-a/lois-liberticides-hemicycle/issues) ou une pull request, avec un lien vers la source : le scrutin officiel pour un vote, l'article ou la décision pour le reste.

Ne modifiez pas à la main `donnees/` ni `site/public/index.html` : changez la source dans `site/`, puis relancez le script. `CLAUDE.md` indique quel fichier contient quoi.

Une erreur connue reste à vérifier : pour l'état d'urgence sanitaire (scrutin n° 2740), les groupes totalisent 578 députés, alors que l'Assemblée en compte 577.

## Licence

- **Code** : [MIT](LICENSE).
- **Textes, notes et mise en forme des données** : [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Vous pouvez les réutiliser en citant ce dépôt.
- **Votes** : ils viennent des scrutins publiés par l'[Assemblée nationale](https://www.assemblee-nationale.fr). Les citations restent à leurs auteurs. Les licences ci-dessus ne les couvrent pas.
