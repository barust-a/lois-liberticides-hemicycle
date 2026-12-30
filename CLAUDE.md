# Lois liberticides et controversées sous Macron

Site qui montre, loi par loi, le vote de l'Assemblée nationale siège par siège, les critiques, les réponses des défenseurs et les sources.

## Où sont les choses

| Quoi | Où |
| --- | --- |
| Dépôt public | https://github.com/barust-a/lois-liberticides-hemicycle ; `barust-a/lois-liberticides` est l'ancien, privé, à ne plus modifier |
| Site en ligne | https://loisliberticideshemicycle.balubalu.fr (projet Netlify `lois-liberticides`) |
| Maquette (canevas Claude Design) | https://claude.ai/artifact/V2S7dKCdQRwyo2SGcYfgN2, copie dans `maquette/` |
| Page d'origine, liberticides seules | https://claude.ai/artifact/KM4q8v8RC3L4Nsrd9rCrHx, copie dans `archive/` |
| Données des 20 lois liberticides, et dirigeants des partis | `donnees/lois-liberticides.json` |
| Données des 20 lois controversées | `donnees/lois-controversees.json` |
| Code source du site en ligne | `site/` : `python3 site/build.py` construit la page |
| Page à publier | `site/public/index.html`, seul fichier du dossier `site/public/` |

La maquette sur le canevas fait foi : `maquette/` en est une copie du 30 décembre 2026. La relire sur le canevas avant de la modifier.

Le site est construit à partir de cette copie : `build.py` prend la mise en page et le code de `maquette/Main.dc.html` et n'en remplace que les données. Pour reporter un changement de design, recopier les fichiers du canevas dans `maquette/`, puis lancer `python3 site/build.py`. `MobileListe` et `MobileFiche` ne sont que des aperçus de `Main` en largeur de téléphone (moins de 700 px).

## Les deux listes

- **Liberticides** : 20 lois classées, notées sur 20 (cinq critères de 0 à 4, poids réglables).
- **Controversées** : 20 lois sans note ni classement. Règle affichée sur le site : une loi du top 20 liberticide n'y figure pas.

La maquette contient les 40 lois.

## Modifier une loi ou un vote

Les fichiers de `donnees/` et `site/public/index.html` sont générés : ne pas les modifier à la main. Changer la source dans `site/`, puis lancer `python3 site/build.py`.

- `edito.py` : textes et notes des liberticides ; il l'emporte sur `lois/<id>.json`, qui contient les votes et les faits.
- `controverses.py` : textes des controversées ; leurs votes sont dans `votes_controverses.txt`, une ligne par scrutin.
- `_partis.json` : dirigeants des partis et présidents de groupe ; `rn15.json` : votes des députés RN non inscrits (15e législature).
- `template.html` : squelette de la page (titre, description).
- `moteur.js` : affiche la maquette sans l'outil de design. Il ne connaît que `sc-for`, `sc-if`, `{{chemin}}`, `ref` et les événements `on…`.
- `site.js` : ce que le site ajoute à la maquette, une adresse par loi (`#id-de-la-loi`), `#controversees` et le bouton retour du téléphone.

`build.py` s'arrête si la somme des groupes ne correspond pas au total officiel d'un scrutin. Il ne reporte rien dans `maquette/`.

## Décisions de design déjà prises

- Nuances pastel de bleu, blanc et rouge, formes arrondies, texte foncé lisible.
- Votes, sur ordinateur : contre en rose, pour en bleu, abstention en blanc (gris dans les barres du tableau des groupes), absents en gris clair. La page d'origine utilisait l'inverse pour « pour » et « contre ».
- Votes, sur téléphone : les mêmes couleurs que sur ordinateur, pour en bleu et contre en rose (alex, 30 décembre 2026 : le vert et l'orange, essayés la veille, étaient moins bien). Pour ne pas confondre avec la gauche et la droite, le bleu et le rose n'y servent qu'au vote : un choix actif est en bleu nuit, le reste est neutre. « Gauche » et « Droite » sont écrits sous l'hémicycle, et les groupes sont rangés par vote.
- Sur téléphone, toucher un groupe dans l'hémicycle fait comme le survol sur ordinateur : le groupe est isolé et un encadré dessous donne ses voix et son dirigeant. Le toucher encore, ou toucher à côté, remet toute l'Assemblée.
- Sur téléphone, pas de cases « pour / contre / abstentions / absents » au-dessus de l'hémicycle : l'encadré du dessous donne déjà ces totaux (alex, 30 décembre 2026).
- Dans la liste, sur téléphone et sur ordinateur, la barre d'aperçu de chaque loi est l'hémicycle déplié : mêmes couleurs, siège par siège, de la gauche à la droite, abstentions et absents compris (alex, 30 décembre 2026).
- Sur téléphone, ce qui s'ouvre doit se voir : une carte par loi avec un bouton « Voir le vote », un chevron sur les sections repliées.
- Deux gros boutons sous l'en-tête choisissent la liste. Ils changent la liste, la fiche, le tableau et la méthode. Jamais les 40 lois mélangées dans une même liste.
- En haut de la version ordinateur, une seule bande : le titre et deux lignes qui disent ce que fait le site. Ni frise, ni chiffres, ni cartes à côté (alex, 30 décembre 2026 : « le moins d'informations possible »).
- Les filtres s'annoncent comme des filtres : « Filtrer par liberté menacée », puis « Trier la liste par ».
- Pas de réglage des poids du classement : le site doit rester simple.
- Pas de bouton « Classement » : c'est l'ordre par défaut, un deuxième clic sur « Date » ou « Contestées » y revient.
- Les colonnes du tableau des groupes ont un titre explicite et une courte explication.

## Règles de contenu

- « Liberticide » est un jugement : chaque fiche dit qui critique et ce que répondent les défenseurs.
- Garder un lien de source pour chaque vote, critique, réponse et décision.
- Ne jamais modifier un chiffre de vote sans relire le scrutin officiel. Pour chaque scrutin, la somme des groupes doit égaler le total.

## Licence

Code sous MIT (`LICENSE`), textes et données sous CC BY 4.0 (détail dans `README.md`). Ne rien ajouter au dépôt qui soit privé ou sous une licence incompatible.

## À faire

1. Vérifier l'état d'urgence sanitaire (scrutin n° 2740) : les groupes totalisent 578 députés au lieu de 577 au maximum.
