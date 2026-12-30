# Audit de lisibilité : slides

Deck français (`slides/index.qmd` et `slides/sections/*.qmd`). 2026-12-30, révision `75d4aec`, aperçu local (HTML et CSS). Aucune vérification à l'œil : les tailles sont calculées dans le repère des slides (1050 × 700 px).

Mesures : 129 slides de contenu, toutes en `.smaller` ; titres à 58 px, texte à 25 px, code à 14 px ; 584 passages colorés, soit 4 par slide en médiane ; 5 apparitions progressives par slide en médiane.

`- [ ]` à traiter · `- [x]` traité.

### Majeur

- [ ] **SLI-01** --- toutes les slides : `.smaller` réduit le texte à 25 px mais laisse les titres à 58 px. Le titre domine et occupe la place qui manque au contenu. **Solution** : dans `slides/custom.css`, titres à 40 px et texte à 28 px ; vérifier ensuite que les slides de SLI-04 ne débordent pas.
- [ ] **SLI-02** --- toutes les slides : l'emphase orange (`.orange`, 250 passages) a exactement la couleur des liens (`#ff562c`). Un mot important ressemble à un lien, et inversement. **Solution** : réserver l'orange aux liens et utiliser une seule couleur d'emphase, le bleu (`.blue2`).
- [ ] **SLI-03** --- toutes les slides : 44 slides ont au moins 6 passages colorés, jusqu'à 18 sur "Les bonnes pratiques à l'ère de l'IA" (`introduction.qmd:66`). Quand tout est souligné, rien ne ressort. **Solution** : un ou deux passages par slide, sur l'idée à retenir.

### Mineur

- [ ] **SLI-04** --- six slides atteignent ou dépassent 99 mots, pour une médiane de 27 : "Bonnes pratiques", première des deux (`git.qmd:65`), "Les bonnes pratiques à l'ère de l'IA" (`introduction.qmd:66`), "Authentification" (`git.qmd:41`), "Gérer les dépendances externes" (`architecture.qmd:107`), "Outils de documentation" (`architecture.qmd:208`), "Documenter son projet" (`architecture.qmd:198`). **Solution** : découper. Pour `git.qmd:65`, sortir l'encadré "Et si j'ai déjà commité un secret ?" sur sa propre slide.
- [ ] **SLI-05** --- texte orange sur fond blanc : contraste de 3,2:1, sous le seuil de 4,5:1 pour du texte courant. **Solution** : foncer la couleur des liens, par exemple `#c93f1a`.
- [ ] **SLI-06** --- blocs de code des sections `yaml101`, `portability` et `deployment` : à 14 px, ils sont presque deux fois plus petits que le texte et difficiles à lire en projection. Seules quelques slides sont concernées. **Solution** : 20 px, en raccourcissant les extraits qui débordent.
- [ ] **SLI-07** --- `slides/index.qmd` (`incremental: true`) : 17 slides demandent au moins 8 clics pour s'afficher en entier (14 pour "Contenu du cours"), ce qui ralentit aussi la relecture par les étudiants. **Solution** : désactiver l'apparition progressive par défaut et la garder là où l'ordre porte le propos.

### À vérifier à l'œil

- Les slides qui débordent en bas, avant et après SLI-01.
- La lisibilité depuis le fond de la salle, en particulier le code.
