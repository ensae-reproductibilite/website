# Audit de lisibilité : site, constats généraux

Ce qui concerne la mise en page de toutes les pages. 2026-12-30, révision `75d4aec`, aperçu local (HTML et CSS). Aucune vérification à l'œil : les tailles et largeurs sont calculées à partir du CSS, pour un écran large.

Mesures : colonne de texte d'environ 750 px pour un texte de 18 px, soit 90 à 100 caractères par ligne ; titres de niveau 1, 2 et 3 à 32, 26 et 23 px ; titre de page jusqu'à 58 px ; code à 16 px ; 109 blocs de code sur 515 ont une ligne de plus de 78 caractères, dont 83 dans `application`.

`- [ ]` à traiter · `- [x]` traité.

### Majeur

- [ ] **GEN-01** --- `_quarto.yml` : les lignes sont trop longues (90 à 100 caractères, pour 60 à 80 visés), ce qui gêne le retour à la ligne dans les longs paragraphes. **Solution** : `grid: body-width: 700px` sous `format: html`, soit environ 650 px de texte et 80 caractères. À traiter avec GEN-02. (Ex LIS-14.)
- [ ] **GEN-02** --- `css/styles.css` : le code est presque aussi grand que le texte, et environ un bloc sur cinq dépasse déjà la largeur disponible. Réduire la colonne aggraverait le défilement horizontal. **Solution** : passer les blocs de code à 14 px, soit environ 75 caractères dans la nouvelle colonne ; couper ensuite à la source les commandes les plus longues (jusqu'à 162 caractères dans `application`).
- [ ] **GEN-03** --- `css/styles.css` : les niveaux 2 et 3 sont presque de la même taille (26 et 23 px), et la hiérarchie d'une section se devine mal. **Solution** : 34, 26 et 20 px, avec nettement plus d'espace au-dessus du titre qu'en dessous.
- [ ] **GEN-04** --- `css/styles.css` (`#TOC`) : les branches `├──` prennent 2em par niveau dans une colonne étroite, alors que beaucoup d'entrées dépassent 40 caractères (31 sur 43 dans `application`, 16 sur 28 dans `architecture`). Le sommaire devient un pavé. **Solution** : retirer les branches, réduire l'indentation à 1em et signaler la section active par un trait coloré.

### Mineur

- [ ] **GEN-05** --- `css/styles.css` : le titre de page (jusqu'à 58 px, vert, avec invite et curseur) écrase le reste de la page. **Solution** : le limiter à 40 px.
- [ ] **GEN-06** --- `css/styles.css:169`, `:478`, `:568` : les curseurs du menu, du sommaire et du titre clignotent sans fin ; seul le réglage système `prefers-reduced-motion` les arrête, ce qui ne suffit pas (WCAG 2.2.2). **Solution** : des curseurs fixes. (Ex LIS-15.)
- [ ] **GEN-07** --- `css/styles.css` (`--term-dim`) : les numéros de section ont un contraste de 2,3:1 en clair et 3,7:1 en sombre, le libellé "terminal" de 2,0:1 et 3,5:1. La même couleur sert à des textes de `_includes/appli-nav.html`. **Solution** : une variable dédiée aux textes, `#5f5e57` en clair et `#9aa1ab` en sombre (au moins 5:1), en gardant `--term-dim` pour les traits. (Ex LIS-16.)
- [ ] **GEN-08** --- légendes de figures : centrées et en italique, elles se lisent mal au-delà d'une ligne ; en sombre, leur gris (`#666`) est à 3,1:1. **Solution** : alignées à gauche, sans italique, un peu plus petites, avec la couleur de GEN-07.
- [ ] **GEN-09** --- `css/styles.css:705` : le cadre des slides intégrées est en 16:9 alors que les slides sont en 3:2. La hauteur limite l'échelle et leur texte tombe à environ 14 px. **Solution** : `aspect-ratio: 3 / 2`, soit environ 16 px à largeur égale, et 14 px une fois GEN-01 appliqué.
- [ ] **GEN-10** --- `css/styles.css` : pointillés sous chaque titre de niveau 2, entre les parties, dans les listes et les panneaux repliables ; les séparations importantes ne ressortent plus. **Solution** : les garder entre les parties de niveau 1 et les retirer sous les titres de niveau 2.
- [ ] **GEN-11** --- `index.qmd` : les 14 cartes de l'accueil forment une grille continue, alors que le menu les range en parties (bases, bonnes pratiques, mise en production, projets). Les images de 300 px repoussent le texte, et la carte "Introduction au codage agentique" n'en a pas. **Solution** : grouper les cartes selon les parties du menu, réduire les images à environ 160 px et ajouter l'image manquante.

### À vérifier à l'œil

- Après GEN-01 et GEN-02 : les tableaux, les arborescences et les blocs de code dans les encadrés d'`application`.
- La lisibilité du thème sombre sur une lecture longue.
- L'affichage sur téléphone, non examiné ici.
