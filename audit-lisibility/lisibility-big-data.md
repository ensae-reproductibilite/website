# Audit de lisibilité : `big-data`

Chapitre `chapters/big-data.qmd` (partie française), 2026-12-30, révision `75d4aec`.

Mesures : 5 698 mots de prose ; 21 paragraphes ou puces de plus de 100 mots (maximum 365) ; 35 phrases de plus de 40 mots ; 5 légendes de plus de 40 mots (maximum 133) ; 142 passages en gras (2,5 pour 100 mots).

`- [ ]` à traiter · `- [x]` traité.

### Majeur

- [ ] **LIS-01** --- `chapters/big-data.qmd:49-75` : 1 235 mots sans sous-titre, des années 1950 au _lakehouse_. Le sommaire n'affiche qu'une entrée, "Évolution des infrastructures de données", et le fil se perd. **Solution** : ajouter des titres de niveau 3 : "Les _data warehouses_ : des données structurées" (l. 51), "Les _data lakes_ : stocker des formats variés" (l. 55), "`Hadoop` : distribuer le stockage et le calcul" (l. 59), "Le déclin de `Hadoop` : découpler stockage et calcul" (l. 65), "Stocker d'abord, structurer ensuite" (l. 69).
- [ ] **LIS-02** --- `chapters/big-data.qmd:65` : un paragraphe de 365 mots enchaîne la co-localisation, l'article de Tigani, ses deux arguments, les nouveaux formats et la conclusion. Cette dernière, qui est l'idée à retenir, arrive en dernière phrase. **Solution** : commencer par la conclusion (découpler stockage et calcul), puis un paragraphe par idée : limite de `Hadoop` ; "les données croissent plus vite que les besoins en calcul" ; "la frontière du _big data_ recule", juste avant la figure correspondante.
- [ ] **LIS-03** --- `chapters/big-data.qmd:97-121` : la section la plus utile du chapitre (976 mots) n'a aucun sous-titre, et le paragraphe de la l. 103 (303 mots) mêle compression, orientation colonne, OLAP et groupes de lignes. **Solution** : créer trois titres de niveau 3, "Les limites des formats texte" (l. 99), "`Parquet` : un format compressé et orienté colonne" (l. 101), "Partitionner un jeu de données" (l. 113), et couper la l. 103 avant "Une propriété essentielle", "Le stockage orienté ligne" et "En pratique".
- [ ] **LIS-04** --- `chapters/big-data.qmd:77-95` : 885 mots sans sous-titre. Le stockage objet, sujet réel de la section, n'est annoncé qu'à la fin du deuxième paragraphe. **Solution** : ajouter "Pourquoi le _cloud_ change la donne" (l. 79) et "Le stockage objet" (l. 83) en niveau 3, et découper la l. 93 (225 mots, 9 passages en gras) en trois paragraphes : passage à l'échelle, autonomie des utilisateurs, découplage.
- [ ] **LIS-05** --- `chapters/big-data.qmd:85-89` : les trois modes de stockage sont comparés en trois paragraphes, ce qui oblige à mémoriser les critères de l'un à l'autre. **Solution** : garder une phrase de définition par mode, puis un tableau "Mode / Organisation / Atouts / Limites / Usage typique".
- [ ] **LIS-06** --- `chapters/big-data.qmd:184-417` : les résultats du _benchmark_ sont dispersés dans quatre sorties console ; la progression, qui est la leçon de l'exercice, n'est jamais visible d'un coup d'œil. **Solution** : ajouter avant la conclusion un tableau récapitulatif "Étape / Approche / Temps / Mémoire", en séparant les mesures sur la région (étapes 1 à 3) de celles sur le fichier complet (étape 4), qui ne sont pas comparables entre elles.
- [ ] **LIS-07** --- `chapters/big-data.qmd:29-45` : l'introduction (535 mots) reste générale et n'annonce le plan que dans son dernier paragraphe ; il n'y a pas d'encadré "Dans ce chapitre". **Solution** : ajouter l'encadré, au format décrit dans `sync-opening-boxes` (aucun chapitre n'utilise encore ce format, décision à prendre pour tout le cours), et raccourcir la l. 43, dont le propos sur les bonnes pratiques est général.

### Mineur

- [ ] **LIS-08** --- tout le chapitre : le gras est trop fréquent pour hiérarchiser. Il couvre parfois une phrase entière (l. 31, 65, 93) et se concentre dans certains paragraphes (9 passages l. 93, 7 l. 99, 6 l. 59 et l. 103). **Solution** : le réserver au terme défini ou à l'idée à retenir, un ou deux par paragraphe.
- [ ] **LIS-09** --- `chapters/big-data.qmd:63`, `:95`, `:115`, `:130`, `:136` : les légendes portent des explications absentes du texte. Celle de `Hadoop` (133 mots) contient la seule explication de "_map_" et "_reduce_". **Solution** : une phrase et la source en légende ; déplacer le reste dans le texte, avant la figure.
- [ ] **LIS-10** --- `chapters/big-data.qmd:99`, `:101`, `:103` : l'orientation ligne ou colonne est abordée l. 99, puis expliquée l. 103, la figure n'arrivant que l. 105. **Solution** : ne garder l. 99 que la conséquence (tout le fichier doit être lu), et placer la figure juste après la définition de "orienté-colonne".
- [ ] **LIS-11** --- `chapters/big-data.qmd:309-330`, `:386-408` : le code reprend presque à l'identique celui de l'étape précédente, sans signaler la ligne qui change. **Solution** : mettre en évidence la ligne du filtre (l. 299, 315, 325, avec l'attribut `source-line-numbers` déjà utilisé dans `_appli22a.qmd`) et celle du chemin de lecture (l. 390, 402).
- [ ] **LIS-12** --- `chapters/big-data.qmd:343` : l'explication (159 mots) du filtre sans effet est dense, et la solution n'apparaît qu'à la fin. **Solution** : couper avant "La raison est structurelle", "Or le fichier" et "Pour bénéficier".
- [ ] **LIS-13** --- `chapters/big-data.qmd:150`, `:154`, `:436` : le renvoi vers l'application fil rouge est répété trois fois, et les l. 150 et 154 introduisent deux fois la même mise en pratique. **Solution** : fusionner ces deux introductions dans la l. 154 et garder le renvoi en conclusion.

### Site

Les constats LIS-14 à LIS-16 concernent toutes les pages : ils sont repris dans `lisibility-general.md` (GEN-01, GEN-06 et GEN-07).
