# Plan d'amélioration du cours, par chapitre (audit du 2026-12-19)

Objectif : amener le cours au niveau des standards qu'il enseigne, sans contrainte de calendrier. Le plan est organisé **par chapitre** : chaque section est conçue pour être une PR de reprise du chapitre (FR, slides FR/EN associées, traduction EN du chapitre). Complète `TODO.md`.

Légende : **[P0]** faux ou cassé, **[P1]** périmé ou incohérent, **[P2]** finition. Les chemins sont relatifs à la racine du dépôt.

## Réserves sur la méthode

- Aucun rendu Quarto n'a été lancé. Points à vérifier par `uv run quarto render --cache` sur les deux profils (`fr`, `en`) : chemins d'images sans extension dans `mlops.qmd`, filtre DuckDB `DEPT IN ('11','31','34')`, fusion de la liste `render` par le profil EN, ancres des iframes.
- Les dépôts frères (`application-correction-admin`, `application`, `application-deployment`) n'étaient pas disponibles localement. L'audit du fil rouge a comparé aux tags GitHub publics, sans lire `src/` ni `gitops/`. Tout ce qui touche à « la correction » est à confirmer.
- Vérifiés directement dans les fichiers : `requires-python >=3.14`, `actions/checkout@v4`, lien tidyverse tronqué, URLs jsonformatter avec backticks, ancre `#/git-rappels`, `pyproject.yaml` dans les slides, `FROM ubuntu:20.04`.

## Décisions à prendre avant de lancer les PR

1. **Évaluation** : soutenance orale, deux modes avec / sans IA, ou format actuel avec politique d'usage de l'IA explicite ? Garder ou remplacer la revue de code (surtout générée) ? Conditionne la PR `evaluation` et la PR `introduction`.
2. **Qualité du code** : Ruff seul, ou Ruff + vérificateur de types (mypy, pyright ou ty) ? Conditionne la PR `code-quality` et l'appli 14 / 15. **Tranché (2026-12)** : `pytest` retenu comme standard pour les tests (le fil rouge, encore en `unittest`, sera aligné dans la PR `application`) ; pour le type checking, **pas de recommandation exclusive** — le chapitre présente `ty` comme très prometteur (Astral, Rust) tout en citant `mypy` comme l'outil le plus établi et répandu à ce jour (décision utilisateur).

## Ordre conseillé des PR (dépendances)

1. `infra` (CI, build) : rend les rendus fiables pour toutes les autres PR.
2. `portability` (outillage `uv`, Dockerfile) : le reste du cours doit s'y aligner.
3. `code-quality`, `projects-architecture`, puis `git`, `yaml101`, `linux101`, `introduction`, puis `agentic-coding` (nouveau chapitre, cf. ci-dessous : s'appuie sur `git`, `code-quality` et `projects-architecture`).
4. `big-data`, `deployment`, `mlops`.
5. `application` (fil rouge), en dernier côté FR, car il dépend des choix des chapitres précédents et des corrections.
6. `parcours` (à refondre avec la décision « évaluation »), puis `evaluation`, `galerie`.

Règles communes à toutes les PR : **la traduction EN est reportée** (consigne réaffirmée par l'utilisateur) : on ne traduit rien, **y compris les slides**, tant que les mises à jour du FR ne sont pas terminées, puis on retraduit tout d'un coup (les corrections de fond sont donc faites en FR uniquement) ; la slide FR associée (`slides/sections/X.qmd`) reste cohérente avec le chapitre ; toute modification d'une étape du fil rouge est reportée dans `application-correction-admin` (demander avant de toucher aux dépôts frères ou aux tags).

---

## PR `infra` : build, CI, performance

Fichiers : `_quarto*.yml`, `.github/workflows/publish.yaml`, `pyproject.toml`, `static/`, `dev-scripts/`, `chapters/references.bib`, `README.md`.

- [x] **#1** **[P0]** Vérifier que le profil EN construit bien `chapters/en/` (la liste `render` de `_quarto.yml` exclut `!chapters/en/`, les profils la fusionnent peut-être mal) et que `_site/en` se retrouve dans le site publié.
- [x] **#2** **[P1]** `publish.yaml` : fait : `actions/checkout@v7` (version reprise du fil rouge, non vérifiée : `gh` indisponible), `permissions: contents: write` (requis par `quarto publish gh-pages`), plus de `cp` de `static/` vers la racine : les chapitres référencent les images en `/static/nom.png` et Quarto ne copie que celles utilisées (`_site/static` passe de 30 à 12 Mo, 27 médias non référencés supprimés, `favicon: static/favicon.ico` déclaré dans `_quarto.yml`), sans dépendance entre les rendus FR et EN. Décision : pas de `enable-cache` (déjà actif par défaut sur les runners GitHub depuis `setup-uv@v6`, gain négligeable : le temps est dans le rendu Quarto). Workflow renommé ; pas d'épinglage de la version de Quarto (décision). Aussi fait : `!/chapters/en/` ajouté à `render` (les brouillons EN étaient rendus dans `_site/chapters/en`) ; chemins sans extension de `mlops.qmd` corrigés (#82), `checkpoint.lua` aligné.
- [x] **#3** **[P1]** `pyproject.toml` : description placeholder remplacée. Décisions : `requires-python >=3.14` conservé ; `quarto` n'est pas déclaré comme dépendance (installé à part).
- [x] **#4** **[P2]** Images (vidéo exclue : décision). Fait : `checkpoint.jpg` 6,1 Mo → 0,3 Mo (1920×1080, qualité 80) ; 11 diagrammes PNG (`API-diag`, `arrow-memory`, `datalake`, `duckdb-multisrc`, `mapreduce-hdfs`, `mlflow-models`, `mlops`, `mlops_lifecycle_complete`, `quarto`, `tracking-server`, `types-storage`) passés en palette 256 couleurs (PSNR ≥ 42 dB, comparaison visuelle sans différence) : `static/` 21,3 → 19,5 Mo. Non touchés : `minio-s3`, `berk`, `data-concept-drift`, `parquet-partitions`, `vvv` (PSNR < 42 dB) et les illustrations génératives 1024² (`army`, `penguin`, `whale`, `snake`, `rocket`, `box`, `kid`, `babypython`, `structure`, `projects-architecture`) : la quantification dégrade visiblement les dégradés, et la compression sans perte ne gagne rien. Ces illustrations, presque toutes non référencées, pèsent ~17 Mo dans le dépôt ; `structure.png` et `projects-architecture.png` sont identiques. `rendre_public_fichier_s3.mp4` (15,7 Mo) non traité.
- [x] **#5** **[P2]** `references.bib` : vérifié : aucun `@vN` en prose (uniquement en blocs de code ou entre backticks), rien à corriger. Reste une décision : `giebler2019leveraging` n'est cité nulle part (le citer dans `big-data.qmd` à propos du _data lake_, ou le retirer).
- [x] **#6** **[P2]** `conclusion.qmd` (`slides/sections/` FR et `en/`) : décision : on laisse tel quel, la conclusion est spécifique aux slides (pas de chapitre associé).
- [x] **#7** **[P2]** Passe orthographe globale FR et EN avec un correcteur (en complément des fautes listées par chapitre). Fait : fautes certaines FR et EN corrigées ; mots ambigus relus et corrigés par l'utilisateur ; anglais américain retenu et appliqué aux fichiers EN existants (à respecter dans les traductions à venir). Décisions : on ignore l'orthographe rectifiée et les anglicismes.
- [x] **#8** **[P2]** Mécanisme commun des iframes de slides : fait. Shortcode `{{< slides ancre >}}` (`_extensions/slides/`, option `title=`) : `<iframe class="slides-embed">` avec `loading="lazy"`, `title` selon le profil et URL relative à la racine du site (`../slides/#/ancre`), style dans `css/styles.css`. Les 9 chapitres FR et les 5 chapitres EN existants l'utilisent ; rendu FR vérifié (`yaml101`). Reste : le lien « cliquer ici » du bloc `<summary>` garde l'URL de production en dur ; ancres à contrôler (`git-rappels` → #22, `title-slide` dans `introduction`) ; les chapitres EN sont exclus du site, leur rendu n'a donc pas été vérifié (à faire à la traduction).
- [x] **#10** Hors dépôt : `TODO.md` à mettre à jour (cases cochées trop tôt ou à reformuler, voir PR `application`). Fait : TODO.md supprimé, tous ses points ouverts sont dans le plan.
- [x] **#137** **[P1]** Ligne vierge manquante avant les listes à puces : dans plusieurs fichiers `.qmd`, une liste à puces suit directement un paragraphe sans ligne vierge intermédiaire, ce qui empêche Quarto de rendre correctement la liste. Fait : 31 occurrences corrigées dans 9 fichiers (`application.qmd`, `_appli16a.qmd`, `_appli16b.qmd`, `_appli22a.qmd`, `code-quality.qmd`, `deployment.qmd`, `en/code-quality.qmd`, `git.qmd`, `portability.qmd`). Règle ajoutée dans `AGENTS.md`.
- [x] **#138** **[P2]** Paragraphes coupés sur plusieurs lignes : de nombreux paragraphes sont étalés sur plusieurs lignes dans les sources `.qmd` (avec ou sans doubles espaces en fin de ligne pour forcer des sauts de ligne). Fait : 260 paragraphes fusionnés en ligne unique dans 33 fichiers (chapitres FR/EN, applications, slides FR/EN). Règle ajoutée dans `AGENTS.md`.

---

## PR `introduction`

Fichiers : `chapters/introduction.qmd`, `chapters/en/introduction.qmd` (existe), `slides/sections/{intro-part1,intro-part2,introduction}.qmd` et `en/`.

- [x] **#11** **[P0]** `chapters/introduction.qmd:245`, EN `:165` : lien vers `/chapters/` au lieu de `/chapters/application.qmd` (corrigé en FR et EN ; les liens `.html` du chapitre EN sont aussi passés en `.qmd`).
- [x] **#12** **[P0]** `slides/sections/introduction.qmd:91` et EN : lien `chapters/linux-101.html` → `linux101.html`.
- [x] **#13** **[P1]** Contenu dans les slides mais pas dans le chapitre : « mur de la production » ajouté en FR (paragraphe avec les trois sources de la slide, sans chiffres : lire les sources si l'on veut les citer) ; LLMOps annoncé comme chapitre à venir (`introduction.qmd`, section « Une ouverture à l'industrialisation ») ; renvoi vers `yaml101` ajouté dans « Faciliter la mise en production ». Décisions : pas de distinction DevOps / DataOps / MLOps ici (réservée au chapitre `deployment`), pas de « Plan de la partie » dans le chapitre. Reste : traduction EN reportée ; slides `intro-part2` (`:nine: LLMOps`) cohérentes avec l'annonce d'un chapitre à venir ; vérifier la numérotation `:six:` à `:nine:` contre `intro-part1.qmd`.
- [x] **#14** **[P1]** Partie sur l'IA : section « Les bonnes pratiques à l'heure de l'IA générative » rédigée en FR (2 puces + paragraphe sur l'usage encouragé) et en EN (4 puces). Reste : synchroniser FR et EN (traduction reportée), renvoyer vers les chapitres concernés (tests, CI, `AGENTS.md`, secrets), ajouter le cadre d'évaluation / déclaration d'usage une fois la décision « évaluation » prise, alléger le gras du dernier paragraphe.
- [x] **#14.1** **[P1]** Slide « Les bonnes pratiques à l'ère de l'IA » dans `slides/sections/introduction.qmd` (FR uniquement, après « Pourquoi s'intéresser aux bonnes pratiques ? ») : reprise de la section #14 du chapitre, avec encart `callout-important` « Utilisation de l'IA dans le cadre de ce cours » (usage encouragé à condition de pouvoir justifier les choix). Announcement du futur chapitre « Bonnes pratiques et codage agentique » dans la slide « Contenu du cours » (voir PR `agentic-coding`). **Traduction EN reportée** : à répercuter dans `slides/sections/en/introduction.qmd` lors de la retraduction globale.
- [x] **#14.2** **[P1]** « Mur de la production » : callout-note ajouté puis **retiré par l'utilisateur**, remplacé sur la slide « La notion de mise en production » par la figure `exploration-production.png` (source ibm.com, incrémentale) — le concept reste documenté dans le chapitre. Reste à faire (discuté, non tranché) : QR codes sur la slide « Ressources », socle minimal dans les slides, harmonisation de la slide Évaluation FR/EN/chapitre.
- [x] **#14.3** **[P2]** Rework des slides d'intro (FR uniquement, traduction EN reportée) : toutes les slides en `.smaller` (intercalaires compris) ; diagramme de Venn `static/venn_data_positions.png` (source mrmint.fr) en colonne droite de « Pourquoi s'intéresser aux bonnes pratiques ? » ; logo Onyxia Datalab complet reconstruit (`static/onyxia-datalab-logo.png` : icône officielle du dépôt onyxia-web + Work Sans Bold instanciée à 700, fond transparent, variante claire navy/orange, mots alignés sur la ligne de base) cliquable vers onyxia.sh en fin de « Modalités pédagogiques » ; iframe de la page d'accueil (`../index.html`, same-origin, pas de récursion) en bas de la slide « Ressources » ; ajouts utilisateur : puce `llm-as-a-service` (llm.lab.sspcloud.fr), callout « honnêteté / contribution de l'IA » sur « Evaluation », item `:six:` codage agentique dans le « Plan de la partie » (cohérent avec la PR `agentic-coding`).
- [x] **#14.4** **[P2]** Fautes corrigées dans `slides/sections/introduction.qmd` (relecture) : « Qu'est-ce qu'un » (`:13`), « deviennent essentiels » (`:70`), « dès le début du projet » (`:78`), « Évaluation » (`:140`, ancre de slide passée de `evaluation` à `évaluation` — aucune référence à l'ancienne ancre dans le dépôt), « au fil des besoins » (`:29`), « data scientist » harmonisé (`:47`), « Sera valorisée l'honnêteté sur : » (`:158`), « méritent d'être enseignées » (`:9`), « Plateforme LLM-as-a-service » (`:132`), « mise en œuvre » (`:25`), alt-text ajouté sur `sexiest-job.png` (`:15`, couverture Harvard Business Review). Placeholder email `:11` (`<prenom>.<nom>@insee.fr`) : **reporté à la retraduction EN finale** (décision utilisateur), la version EN liste déjà les trois adresses.
- [x] **#15** **[P2]** Typos : « scientique », « résultas », « compétitifs », « s'adressent », « œuvre » corrigés. Ajouts : « en termes de », « développées », « À l'inverse / À l'instar », espaces avant `:`, guillemet fermant de la note `notenom`, `;` avant « nous avons ainsi », double espaces.
- [x] **#9.1** **[P2]** Texte alternatif : fait pour l'introduction — `chapters/introduction.qmd` : aucune figure sans alt-text ; slides `introduction.qmd` : alt-text ajouté sur `sexiest-job.png` (couverture Harvard Business Review), les autres figures ont une légende « Source : … » ou un `fig-alt` (logo Onyxia).

---

## PR `linux101`

Fichiers : `chapters/linux101.qmd` (pas de slides dédiées, pas de version EN). **PR #60 fusionnée (2026-12-21, commit `2ed6fc1`)** : tous les items ci-dessous sont faits, sauf les « Reste » signalés.

- [x] **#16** **[P0]** `:39` lien Katacoda (arrêté en 2022, renvoie 403) : remplacer par un bac à sable actif (Codespaces ou terminal Onyxia) ou supprimer. Fait (PR #60) : remplacé par [GitHub Codespaces](https://github.com/features/codespaces) (`:39`) ; le SSP Cloud reste recommandé en premier.
- [x] **#17** **[P0]** `:51-52` placeholders `(XXXXXXXX)` / `(XXXXXX)` à relier à `/chapters/portability.qmd`. Fait (PR #60) : placeholders supprimés, liens réels vers `/chapters/portability.qmd` (`:51`, `:216`, `:267`, `:384`) ; la puce `(base)` conda a disparu de la description du terminal, qui décrit désormais `onyxia@vscode-python-...` — capture `static/terminal.png` remplacée en conséquence.
- [x] **#18** **[P0]** `:283-293` exemple de script incohérent : exécuté avec `section2 chapitre3`, vérifié avec `ls formation/section1/chapitre2/`, sortie `text.txt` au lieu de `test.txt`, chemin absolu `/home/coder/work/formation`. Fait (PR #60) : script réécrit avec arguments `$1`/`$2` et `FORMATION_DIR=formation` (chemin relatif) ; `bash monscript.sh section2 chapitre3` est vérifié par `ls formation/section2/chapitre3/` qui affiche bien `test.txt` ; l'explication de `mkdir -p` est corrigée (« créer les dossiers parents intermédiaires » au lieu de « agir de manière récursive »).
- [x] **#19** **[P1]** `:342-344` sortie `apt update` Debian `bullseye` ; `:301` choisir et nommer une version actuelle (`bookworm` ou `trixie`). Fait (PR #60) : le chapitre utilise désormais `Ubuntu 24.04 LTS` (nom de code `noble`), qui équipe les services du SSP Cloud (`:308`) ; toutes les sorties `apt` (`install -y tree`, `remove -y tree`, `update`) sont des sorties réelles `noble`, complètes (plus de `bullseye` ni de `...` tronqué).
- [x] **#20** **[P1]** `:119` avertir que `rm -r` et `cp -R` sont irréversibles ; ajouter une section sur la lecture d'une commande avant de la coller (`sudo`, `rm -rf`), pertinente avec les assistants IA. Fait (PR #60) : callout-warning « Attention : commandes irréversibles » dans « Manipulation de fichiers » (`:140-148`) — `rm`, `cp`/`mv` qui remplacent un fichier existant, vérification du chemin avec `ls` au préalable — et paragraphe « lire et comprendre une commande avant de la coller », avec `sudo`, `rm -rf` et la provenance (assistant IA ou site web).
- [x] **#21** **[P2]** Alt-text et orthographe ; vérifier l'alignement avec la slide d'intro qui renvoie au chapitre. Fait (PR #60) : alt-texts descriptifs sur les deux figures (voir #9.2) ; orthographe reprise (« aux parties sensibles », « taper », « permissions adéquates », « serveurs », « variables d'environnement », etc.) ; la slide d'intro (`slides/sections/introduction.qmd:92`) renvoie bien vers le chapitre. Reste (corrigé après la PR #60) : deux coquilles (`:37` « seront illustrées » → « illustrés » ; `:84` point manquant après `/home/<username>`) et la phrase `:91` qui renvoyait à des « exercices de fin de chapitre » absents du chapitre (remplacée par une invitation à pratiquer dans un terminal).
- [x] **#9.2** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/linux101.qmd` (1 figure). Fait (PR #60) : `terminal.png` (`:47`) et `linux_fs.jpg` (`:74`, attribut `alt` sur le `<img>`) ont chacun un alt-text descriptif. Note : l'audit ne recensait qu'1 figure, il y en a en fait 2.
- [x] **#133** **[P1]** Blocs de sortie de commandes étiquetés `{.python}` alors que ce sont des sorties de terminal : recolorés en `{.bash}` dans tout le chapitre (PR #60).
- [x] **#134** **[P1]** Section « Variables d'environnement » alignée sur l'environnement du cours : les exemples conda (`CONDA_PYTHON_EXE`, `$PATH` en `/home/coder/local/bin/conda/...`) sont remplacés par des exemples SSP Cloud / Onyxia (`/home/onyxia`, `.venv` géré par `uv` en tête du `$PATH`, `:213-216`), avec renvoi vers `portability.qmd` — à garder cohérent avec la PR `portability` (#63).
- [x] **#135** **[P2]** Nouvelle section « Pour aller plus loin » (`:380`) : synthèse des notions du chapitre et renvois vers les chapitres `portability`, `git` et le fil rouge (PR #60).
- [x] **#136** **[P2]** Sorties de commandes rendues exactes (PR #60) : `sudo ls /root` ne prétend plus que `/root` est vide ni que `ls` renvoie une chaîne vide ; `apt install -y tree` montre une sortie complète réaliste au lieu d'un `...` tronqué.

---

## PR `git`

Fichiers : `chapters/git.qmd`, `slides/sections/git.qmd` et `en/` (slides EN existent).

- [x] **#22** **[P0]** `:12,17` ancre `#/git-rappels` → `#/le-travail-collaboratif-avec-git`. Fait : lien « cliquer ici » et shortcode `{{< slides >}}` mis à jour.
- [x] **#23** **[P0]** `:182` shortcode Hugo `{{< ref "/content/deployment.md" >}}` → `[mise en production](/chapters/deployment.qmd)`. Fait.
- [x] **#24** **[P0]** `:121,125` « Git calcule les différences… » contredit `:200` (commit = instantané). Fait : section réécrite pour expliquer que Git stocke des instantanés complets, que les diffs sont calculés à la volée (affichage, fusion), que la compression delta dans les packfiles est une optimisation de stockage efficace pour le texte mais inefficace pour les binaires (d'où le gonflement du dépôt).
- [x] **#25** **[P1]** `master` → `main` partout et dans les sorties `git log` / `git branch`. Fait : toutes les occurrences remplacées (prose, blocs de code, sorties de commandes) ; la mention « terme tendant à disparaître au profit de `main` » simplifiée en `main` directement.
- [x] **#26** **[P1]** Contradiction « ne pas fusionner manuellement » vs commandes détaillées : réconcilié. Section divergence enrichie avec les trois stratégies (fast-forward, merge, rebase) et intégration du graphique `branches.png` des slides. Procédure de résolution de conflits modernisée : `git fetch origin` + `git merge origin/main` ou `git rebase origin/main`. Option « Rebase and merge » ajoutée aux stratégies de fusion.
- [x] **#27** **[P1]** Authentification : section complétée avec HTTPS + PAT (jetons classiques et fine-grained), callout warning sur la dépréciation du mot de passe (août 2021), credential helpers, `gh auth login`, mention brève de SSH (non utilisé car conteneurs éphémères), et `git config user.name/email` pour l'attribution des commits.
- [x] **#28** **[P1]** `:292-294` (ligne ~481 à l'audit) rôles et protection de branche « réservés aux organisations payantes » : périmé et doublement faux — les rôles existent sur les dépôts personnels (collaborateurs `read`/`write`/`maintain`/`admin`), les organisations peuvent être gratuites (GitHub Free for organizations), et protection de branche + CODEOWNERS sont **gratuits sur les dépôts publics** (payants seulement pour les dépôts privés). Fait : phrase corrigée et nouvelle sous-section « Faire respecter les rôles : protéger la branche `main` » dans `chapters/git.qmd` (règles de protection de branche, CODEOWNERS, status checks requis avec renvoi vers `deployment.qmd` et la partie « automatisation » de l'application fil rouge, mention des rulesets) ; rendu FR vérifié. Pas de chapitre EN `git` ni de slide sur les rôles : rien à synchroniser.
- [x] **#29** **[P1]** `:171-172` « à l'impératif » mais le bon exemple est nominal et le mauvais impératif. Fait : callout *Conventional Commits* déjà ajouté au chapitre ; limite de caractères abandonnée (détail, décision utilisateur) ; puce « style » reformulée — au lieu d'imposer l'impératif (contredit par tous les exemples du chapitre, callout compris), elle demande un message **comprehensible hors contexte** et **cohérent avec la convention du projet**, en expliquant que l'impératif est une convention anglophone (le message complète « *If applied, this commit will…* ») et que le français utilise plutôt des formes nominales. Rendu FR vérifié.
- [x] **#30** **[P1]** `:123,133,137` rien sur les `.ipynb`, ni sur un secret ou `.env` déjà commité, ni sur la limite de 100 Mo, Git LFS, DVC. **Fait** : callout-warning « Le cas particulier des notebooks Jupyter » dans « Uniquement des fichiers texte » (`.ipynb` = texte JSON long, structuré, changeant à chaque exécution ; `nbstripout`, `jupytext`) ; sous-section « Pas d'informations locales ni de secrets » complétée (secrets en variables d'environnement dans un `.env`, `python-dotenv`) + callout-warning « Un secret commité ne se supprime pas » (rotation des credentials, déclaration de l'incident et surveillance des logs, nettoyage d'historique `git filter-repo`/BFG complexe et dangereux ou nouveau dépôt à historique propre) ; en section `.gitignore`, paragraphe `.env` / `.env.example` + callout-note « Les `.gitignore` standard des langages » (modèles du dépôt `github/gitignore` sélectionnables à la création du dépôt, exemple du `.gitignore` Python qui inclut `.env`). Rendus FR vérifiés. **Non traités, item clos par décision utilisateur** : limite de 100 Mo, Git LFS, DVC ; le *secret scanning* / *push protection* a été retiré du chapitre lors de l'édition finale. **Répercussion différée** : l'alignement de la section secrets de `projects-architecture.qmd` (qui recommande un `secrets.yaml`) est reporté à la PR `projects-architecture` (cf. #53).
- [x] **#31** **[P1]** `:107-111` `Jupyter-git` → `jupyterlab-git` ; ajouter la vue Source Control de VS Code et `gh` ; `git checkout` → `git switch` / `git restore` (`:242,245,315`). **Fait** : section « Implémentations » — puce « client en ligne de commande » reformulée (« c'est celle à laquelle ce cours forme en priorité, via le terminal ») ; l'interface **Source Control de VSCode** ajoutée en premier des interfaces graphiques, présentée comme la plus aboutie et celle recommandée **parmi les interfaces graphiques** (décision utilisateur : le cours forme en priorité au CLI terminal) ; `Jupyter-git` renommé en [`jupyterlab-git`](https://github.com/jupyterlab/jupyterlab-git) (avec lien, accord « elle… limitée »). `git checkout` remplacé par `git switch` aux 4 occurrences de code (`:326,377,394,475`) + phrase explicative en prose (`:323` : `git switch`/`git restore` depuis Git 2.23, double rôle de `git checkout` source de confusion). Rendus FR vérifiés. **Décision utilisateur** : `gh` écarté du cours (rester au maximum sur les outils open source non spécifiques à une plateforme) — règle ajoutée dans `website/AGENTS.md`. **Reste (mineur)** : la figure `static/gitallinone.png` (alt-text `:72`) montre encore `checkout` dans l'image elle-même.
- [x] **#32** **[P1]** Ajouter une section « commits d'un agent » : relire le diff, petits commits atomiques, trailer `Co-authored-by`, `.gitignore` avant la première session, fichiers d'instructions (`AGENTS.md`). **Clôturée sans modification du chapitre `git` (décision utilisateur)** : tous les liens « bonnes pratiques / codage agentique » seront traités dans le chapitre dédié à venir (PR `agentic-coding`, cf. #129-131), pas dans le chapitre `git`.
- [x] **#33** **[P2]** Typos. Fait : « En principe » → « En pratique », « les application » → « les applications », « vous pouvez utilisez » → « vous pouvez utiliser », « des les regénérer » → « de les régénérer », « ficher/dossier » → « fichier/dossier », « Rappellons » → « Rappelons », « quite à » → « quitte à », « se sont passés » → « se sont passées », « à instant donné » → « à un instant donné », « A cause » → « À cause », « A chaque » → « À chaque », « A priori » → « À priori », « s'est accompagnée » → « s'est accompagné », « versionné » → « versionnés » (accord). Les coquilles « intéragissant », « reproductiblité », « initialité », « régulièreemnt », « impacer », « réconcillier », « porjet », « contributer » et « couteuse » étaient déjà corrigées dans le fichier.
- [x] **#9.3** **[P2]** Texte alternatif. Fait : alt-text descriptif ajouté sur les 5 figures de `chapters/git.qmd` (`fichiers_multiples.png`, `gitallinone.png`, `newbranch.png`, `divergence.png`, `ghflow.png`) et sur la figure `ghflow.png` des slides `git.qmd`.

---

## PR `yaml101`

Fichiers : `chapters/yaml101.qmd`, `slides/sections/yaml101.qmd` et `en/`.

- [x] **#34** **[P0]** `:89` URLs jsonformatter avec backticks (les slides ont les bonnes URLs). Fait : URLs corrigées en `https://jsonformatter.org/yaml-to-json` et `https://jsonformatter.org/json-to-yaml` (backticks retirés des URLs).
- [x] **#35** **[P0]** `:169` « GitHub Actions repose sur la spécification Mustache » : faux, à retirer. Fait : référence Mustache supprimée, phrase simplifiée.
- [x] **#36** **[P0]** Manifeste K8s sans `apiVersion` et `value: true` invalide (env attend une chaîne) : chapitre `:75-85,151-165` et slides `:40-51,95-110`. Fait : `apiVersion: v1` ajouté à tous les manifestes (chapitre et slides, y compris la comparaison YAML/JSON et le bloc Python) ; `value: true` → `value: "true"` (chaîne) partout ; explication du typage YAML ajoutée (guillemets pour forcer une chaîne, `Kubernetes` attend une string pour `env`) ; dans le bloc Python, `False` → `"false"` avec explication (booléen Python produirait un booléen YAML refusé par K8s).
- [x] **#37** **[P1]** Le lien `yamllint.com` dans les slides est l'outil en ligne : nommer aussi le paquet `yamllint`. Fait : slides et chapitre mentionnent désormais le paquet [`yamllint`](https://yamllint.readthedocs.io/) et l'outil en ligne. Ajouté dans le chapitre (callout validation) : section « Pièges du typage implicite (YAML 1.1) » (`yes`/`no`/`on`/`off` → booléens, « problème de la Norvège », `null`/`~`), section « Ancres et alias » (`&`, `*`, `<<:`), section « Valider avant d'appliquer » (`kubeconform`, `kubectl apply --dry-run=client`, `kubectl diff`).
- [x] **#38** **[P2]** `:10` `eval: true` alors que la règle du projet est `eval: false` (le rendu écrit `api-deployment.yaml` dans le dépôt) ; `yaml.dump` trie les clés par défaut. Fait : `eval: false` dans le frontmatter ; note ajoutée sur le tri alphabétique des clés par `yaml.dump` et l'option `sort_keys=False`.
- [x] **#39** **[P2]** Typos : `:137` « un certains nombres », `:225` « tout a long » ; slides `:60` « prône » (→ sujet aux erreurs), `:15` indentation à un espace vs « 2 espaces » sur la slide suivante. Fait : « un certain nombre », « tout au long », « Plus sujet aux erreurs », indentation corrigée à 2 espaces dans le bloc YAML des slides.

**Synchronisation chapitre / slides** : les grands messages sont alignés (définition YAML, YAML vs JSON, caractéristiques, validation, GitOps, même manifeste K8s corrigé). Différences assumées : le chapitre a une section « Utilisation programmatique » (PyYAML) absente des slides, et un callout validation beaucoup plus détaillé (YAML 1.1, ancres, kubeconform) ; les slides séparent « Pourquoi YAML » et « GitOps » en deux slides là où le chapitre fusionne. Traduction EN reportée (règle commune).

---

## PR `code-quality`

Fichiers : `chapters/code-quality.qmd`, `chapters/en/code-quality.qmd` (existe, 390 lignes vs 719), `slides/sections/code-quality.qmd` et `en/`.

**Priorités utilisateur (2026-12)** : passer à `uv` et oublier complètement conda ; `requirements.txt` mentionné à titre d'information seulement, plus comme standard pertinent. Ruff recommandé comme outil principal ; Black mentionné uniquement pour l'historique. Traduction EN et impacts de l'IA traités dans d'autres PR.

**Désynchros chapitre / slides constatées** : les slides FR/EN et le chapitre FR/EN mentionnent tous Pylint + Black comme outils de référence, sans Ruff. Le chapitre FR enseigne conda en note de bas de page alors que le fil rouge utilise `uv`. Les slides sont plus synthétiques (normal) mais doivent rester cohérentes sur les outils recommandés.

- [x] **#40** **[P0]** `:83`, EN `:61` URL tidyverse tronquée (`/googl`). **Fait** : URLs vérifiées, elles sont correctes dans les versions actuelles (`https://style.tidyverse.org/` et `https://google.github.io/styleguide/Rguide.html`).
- [x] **#41** **[P0]** `:502`, EN `:328` indice « colonnes `e` et `g` » alors que le jeu n'a que a–f. **Fait** : corrigé en « colonnes `e` et `f` » (l'erreur de copier-coller est sur la colonne `f` qui utilise `'e'`).
- [x] **#42** **[P0]** ~`:662` `def calcul_moyenne(...) -> pd.DataFrame` renvoie un scalaire : `-> float`. **Fait** : type de retour corrigé en `-> float` et explication ajustée.
- [ ] **#43** **[P1]** Outillage : remplacer Pylint + Black par Ruff comme outil principal ; Pylint et Black mentionnés uniquement pour l'historique. **Fait (FR)** : sections linters/formatters réécrites autour de Ruff ; contenu type checking (`ty`/`mypy`) présent dans le principe 4 (cf. #141). **Décision utilisateur (2026-12)** : pas de cas pratique pre-commit/CI dans `code-quality` — on y évoque seulement les outils, l'automatisation sera traitée dans la partie CI de `deployment.qmd` (PR `deployment`, #76) et dans le fil rouge. **Fait en conséquence** : callout de fin de chapitre « Pour aller plus loin : automatiser ces contrôles » ajouté, qui renvoie vers `deployment.qmd` et `application.qmd`. ⚠️ `deployment.qmd` est actuellement une page « en construction » : le renvoi pointera vers cette page tant que la PR `deployment` n'aura pas rédigé le chapitre. **Reste** : répercussion EN uniquement (relevée de la retraduction globale : le chapitre EN enseigne encore PyLint/Black et décrit Ruff de travers). Arbitrage type checker **tranché** : pas de recommandation exclusive, `ty` présenté comme prometteur et `mypy` cité comme le plus standard à ce jour (décision utilisateur).
- [x] **#44** **[P1]** Notes sur les environnements (`:340-344`, EN `:221`) : uniquement `requirements.txt` et conda ; aligner sur `pyproject.toml` + `uv`. **Fait (FR)** : note de bas de page `[^environnement]` réécrite pour présenter `pyproject.toml` + `uv` comme standard, `requirements.txt` mentionné à titre d'information historique, conda non mentionné. **Reste (EN)** : à répercuter lors de la retraduction.
- [x] **#45** **[P1]** `fix_missing` modifie son entrée et `df['a'] = fix_missing(df['a'])` est signalé par pandas : utiliser `x.replace(-99, np.nan)` ou `x.mask(x == -99)`. **Fait** : fonction réécrite avec `x.replace(-99, np.nan)` dans les trois versions de l'exemple progressif.
- [x] **#46** **[P1]** « monades » (`:328`, EN `:223`) est un terme mal employé. **Fait (FR)** : remplacé par « modules » / « petites unités cohérentes ». **Reste (EN)** : à répercuter.
- [x] **#48** **[P2]** Typos. **Fait (FR)** : « recontre » → « rencontre » (note 2), « formater » → « formatter », « quelques peu » → « quelque peu », « On créé » → « On crée », « au moins deux trois » → « au moins trois », « Limite les risques » → « Limitent les risques » (accord, ×2), « Merci _ChatGPT_ » retiré. **Reste (EN)** : « guidestyle » (`:107`), `description-en` encore en français, « Thanks _ChatGPT_ » (`:257`) — à traiter lors de la retraduction EN.
- [x] **#9.4** **[P2]** Texte alternatif. **Fait** : l'image `berk.png` (strip « Les joies du code ») a été **supprimée de partout** (décision utilisateur) — remplacée dans `code-quality.qmd` FR et EN par la citation du Tidyverse Style Guide en ouverture, simplement retirée de `portability.qmd`. Le fichier `static/berk.png` a été supprimé.
- [x] **#140** **[P1]** Slides FR/EN : section « Outils » mentionne uniquement Pylint et Black. **Fait** : Ruff ajouté comme outil recommandé (linter + formatter), Pylint/Black marqués « historique » / « legacy », et catégorie « Type checkers » ajoutée avec `ty` (Astral) et `mypy` — cohérent avec l'encart « vérificateurs de types » du chapitre (#43). **Note** : l'utilisateur a ensuite retiré la catégorie « Type checkers » des slides FR (ty est désormais traité dans le principe 4, cf. #141).
- [x] **#141** **[P1]** Nouveau principe 4 « Tests et contrôles de validité » (demande utilisateur, ajouté d'abord dans les slides FR puis répercuté dans le chapitre). **Fait (FR)** : chapitre — principe 1 renommé « Adopter les standards de qualité du code » (aligné sur les slides), nouvelle section « Principe 4️⃣ : Appliquer des tests et des contrôles de validité » avec pytest (tests unitaires + tests d'intégration), `ty`/`mypy` (vérification de types, contenu déplacé depuis l'encart du principe 3) et un encart sur la complémentarité tests/type checking ; slides FR — slide de contenu du principe 4 ajoutée (l'utilisateur avait ajouté le 4e item dans « Principes généraux » sans slide dédiée). **Reste** : répercussion EN (chapitre + slides), et **incohérence à traiter plus tard** : le fil rouge (`_appli9.qmd`) utilise `unittest` alors que le chapitre recommande `pytest` — **décision utilisateur : pytest retenu comme standard, mais ne pas toucher au fil rouge pour l'instant** ; l'alignement de l'appli 9 se fera dans la PR `application` (lier aussi à #50 qui demande pytest dans `projects-architecture`).
- [x] **#142** **[P2]** Sorties de commandes simulées dans `code-quality.qmd` (demande utilisateur, sur le modèle de `linux101.qmd`) : ajouter des sorties de terminal vraisemblables après les commandes `ruff check`, `ruff check --fix`, `ruff format`, `pytest` et `ty check` pour montrer le comportement attendu. **Fait (FR)** : sorties **réellement exécutées** dans un projet jetable (ruff 0.17.8, pytest 9.2.0, ty 1.5.0) puis intégrées — convention `linux101` adoptée (bloc commande `{.bash filename="terminal"}` + bloc sortie `{.bash}`) ; exemples alignés sur le code du chapitre (mêmes fichiers, mêmes numéros de ligne) ; cas passant et cas en échec montrés pour pytest, erreur détectée et correction `--fix` pour Ruff. Seul le `rootdir` pytest a été adapté (`/tmp/...` → `/home/onyxia/work/mon-projet`). **Reste** : répercussion EN lors de la retraduction.
- [x] **#143** **[P1]** Cellule Python qui s'exécutait au rendu de `code-quality.qmd` (constat utilisateur). **Cause** : le chapitre FR inclut le fichier EN via `{{< include "/chapters/en/code-quality.qmd" >}}` dans un div `when-profile="en"`, or Quarto résout les includes **avant** le filtrage par profil — le contenu EN fait donc partie de la source du document même en rendu FR. Or `chapters/en/code-quality.qmd` contenait un bloc exécutable ```` ```{python} ```` avec `#| eval: true` (l'exemple « Thanks ChatGPT » AverageCalculator, ligne 248), ce qui déclenchait le démarrage du kernel Jupyter (1 cellule). **Fait** : bloc converti en simple bloc d'affichage ```python (aligné sur la version FR et la convention du projet « code chunks not executed ») ; vérifié au rendu : plus de kernel pour ce chapitre. **Découvert au passage (pré-existant, non traité)** : warning « Duplicate note reference '2' » — le FR et l'EN définissent chacun leurs notes `[^1]`/`[^2]`, qui entrent en collision puisque l'include est résolu avant le filtrage par profil ; même mécanisme pour l'identifiant `sec-new-formats` dupliqué dans `big-data.qmd` (à traiter dans la PR `big-data`). Piste : préfixer les ids de notes/ancres par langue, ou revoir le mécanisme d'include FR/EN. À traiter lors de la retraduction EN globale.
- [x] **#144** **[P1]** Suppression de tous les kernels Python au rendu (demande utilisateur : « le comportement par défaut doit être eval=false », avec sorties capturées en statique si nécessaires). **Constat clé** : le projet a déjà `eval: false` en défaut global (`_quarto.yml`), mais Quarto démarre quand même un kernel Jupyter dès qu'un bloc ```` ```{python} ```` exécutable existe dans la source résolue (même non évalué) — vérifié empiriquement. Seule solution : ne plus avoir aucun bloc exécutable. **Fait** : (a) `big-data.qmd` FR + EN — 20 blocs convertis en blocs d'affichage `{.python}`, le repli de code préservé via `<details class="code-fold">` + `<summary>` (structure HTML identique à l'ancien rendu, vérifié par comparaison : 9 details et 22 blocs colorés avant/après) ; (b) `yaml101.qmd` — 6 blocs convertis, les sorties `print` **réellement exécutées dans un env de dev** (PyYAML 6.0.4) puis collées en blocs console statiques ; la cellule cachée `include: false` qui écrivait `api-deployment.yaml` a été remplacée par le **contenu du fichier montré en clair** (bloc `{.yaml filename=...}`) — il était invisible jusqu'ici alors que le prose s'y réfère. **Bonus CSS** : règle `details > summary p { margin: 0; display: inline; }` ajoutée dans `css/styles.css` pour neutraliser les `<p>` que Pandoc enveloppe dans les summaries des blocs repliables situés dans des listes. **Vérifié** : 0 kernel démarré sur les profils FR et EN. **Non traité** : `_appli18.qmd` contient un bloc `{ojs}` (Observable JS, évalué côté navigateur, pas de kernel Python) — hors scope. Note : les summaries de certains blocs EN big-data sont restés en français (« Dérouler pour... », « Correction de... ») — à reprendre lors de la retraduction EN.

---

## PR `projects-architecture`

Fichiers : `chapters/projects-architecture.qmd`, `chapters/en/projects-architecture.qmd` (existe, partiellement en français), `slides/sections/projects-architecture.qmd` et `en/`.

- [ ] **#49** **[P0]** `:36` (EN ~`:30`) le lien « voir chapitre dédié » de Git pointe vers `application.qmd` : `/chapters/git.qmd`.
- [ ] **#50** **[P0]** Test unitaire : `def test_erreur` sans corps (erreur de syntaxe), sortie « Ran 1 test » pour 3 tests, exemple uniquement `unittest` ; passer à `pytest`.
- [ ] **#51** **[P1]** Outillage obsolète : `pip install cookiecutter` (`:222`), `setup.py`, `tox.ini` (`:254-257`). Arbre cookiecutter-data-science v1 (`setup.py`, `requirements.txt`, Sphinx) et commande `cookiecutter https://github.com/drivendata/...` ; la v2 utilise `ccds` et `pyproject.toml`. Vérifier l'arbre, mentionner `copier`, backends de build (`uv_build`, hatchling, flit) et le layout `src`.
- [ ] **#52** **[P1]** Incohérence slides / chapitre : les slides montrent `notebooks/`, `reports/figures/`, `data/interim`, fichiers R ; le chapitre `output/`, `data/derived`, `src/report.qmd`, fichiers `.py`. Slides : « exploration = notebooks, industrialisation = package » ; chapitre : « préférer les scripts aux notebooks ». Aligner sur le message nuancé.
- [ ] **#53** **[P1]** Contenu seulement dans les slides : « chemins relatifs uniquement » (`:40`), figure `img/project-modularity.png` (2e niveau de structure). Contenu seulement dans le chapitre : secrets (`secrets.yaml` → variables d'environnement, `.env`, python-dotenv, coffre), tests, séparation code / données / environnement. **Incohérence à traiter dans cette PR** (constatée lors de #30, correction différée ici, décision utilisateur) : la section « Configurations sensibles : secrets et jetons » de `projects-architecture.qmd` recommande un `secrets.yaml` non versionné lu via `yaml.safe_load`, alors que `git.qmd` enseigne désormais les variables d'environnement dans un `.env` déclaré au `.gitignore` (avec `.env.example`, `python-dotenv`, callout sur la rotation en cas de leak) — aligner la section secrets sur le chapitre `git` (variables d'environnement / `.env`), en gardant la cohérence avec les slides.
- [ ] **#54** **[P1]** `.gitlab-ci.yml` écrit `gitlab-ci.yml` (point manquant).
- [ ] **#55** **[P2]** Ajouter : un gabarit vérifié plutôt qu'un arbre généré, conventions (`pyproject.toml`, `src`, `tests/`).
- [ ] **#9.5** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : chapitre : aucune `![]()` vide, mais vérifier les figures avec légende (alt-text = description, pas la légende) ; slides `projects-architecture.qmd` (1).

---

## PR `agentic-coding` : nouveau chapitre « Bonnes pratiques et codage agentique » (à construire)

Chapitre annoncé dans les slides (`slides/sections/introduction.qmd`, slide « Contenu du cours » : « Bonnes pratiques et [**codage agentique**]{.blue2} (nouveauté 2026-2027 :sparkle:) ») mais pas encore écrit. S'insère dans la partie « bonnes pratiques de développement », après `git`, `code-quality` et `projects-architecture` dont il réutilise les notions.

Fichiers : `chapters/agentic-coding.qmd` (à créer, **nom à trancher**), `slides/sections/agentic-coding.qmd` (à créer), `_quarto-fr.yml` (navbar), `slides/index.qmd` (include), `chapters/introduction.qmd` (renvoi). Traduction EN reportée (règle commune).

- [ ] **#129** **[P0]** Rédiger le chapitre FR à partir de la section « Les bonnes pratiques à l'heure de l'IA générative » de `chapters/introduction.qmd` et de la slide « Les bonnes pratiques à l'ère de l'IA » (qui contient déjà un encart « Utilisation de l'IA dans le cadre de ce cours »). Contenu possible : fichiers d'instructions (`AGENTS.md`) pour encoder les conventions en amont ; revue de code généré (relire le diff, petits commits atomiques, trailer `Co-authored-by`) ; tests comme spécification donnée à l'agent ; hygiène des secrets et `.gitignore` avant la première session ; limites (code non maîtrisé, hallucinations) et rôle d'interface renforcé du *data scientist*.
- [ ] **#130** **[P1]** Créer les slides associées (`slides/sections/agentic-coding.qmd`), les inclure dans `slides/index.qmd`, ajouter le chapitre à la navbar de `_quarto-fr.yml`, et ajouter un renvoi depuis `chapters/introduction.qmd` (section IA générative) ainsi qu'un lien dans la slide « Contenu du cours » (comme les autres chapitres).
- [ ] **#131** **[P1]** Articuler avec les items existants qui préparent le sujet : #32 (commits d'un agent, `AGENTS.md` — clôturé sans traitement dans la PR `git`, **à traiter ici**), #47 (ère de l'IA — PR `code-quality`), #105 (robustesse à l'IA du fil rouge), et avec la décision n° 1 (politique d'usage de l'IA dans l'évaluation : aligner l'encart de la slide d'intro et le chapitre `evaluation.qmd`).
- [ ] **#132** **[P2]** Traduction EN reportée (règle commune) : chapitre, slides, navbar `_quarto-en.yml`.

---

## PR `big-data`

Fichiers : `chapters/big-data.qmd`, `chapters/en/big-data.qmd` (existe, restes de français), `slides/sections/big-data.qmd` et `en/`.

- [ ] **#56** **[P0]** ~`:441,541,554` requêtes DuckDB filtrées sur `DEPT IN ('11','31','34')` alors que `RPindividus_24.parquet` ne contient que la région 24 (départements 18, 28, 36) : résultat vide. Le code Arrow et la consigne utilisent 18/28/36, et la correction mélange `RPindividus.parquet` et `_24.parquet`. **À vérifier** puis unifier fichier et liste de départements.
- [ ] **#57** **[P0]** ~`:135-200` décorateur de benchmark : `math` non importé, `convert_size` mal indentée, `wrapper(return_output=False, *args, **kwargs)` fait de `return_output` un premier argument positionnel, exécute la fonction deux fois si `return_output=True`.
- [ ] **#58** **[P1]** `memory_profiler` n'est plus maintenu (`tracemalloc`, `memray`) ; `os.system("mc cp ...")` (`:128,151`) → `subprocess`, `requests` ou `curl` ; `:156` l'URL de `curl` est incomplète (`https://projet-formation/...`).
- [ ] **#59** **[P1]** Absents : Polars (évaluation lazy / streaming, alternative naturelle à pandas) ; `to_pandas()` et dtypes PyArrow / pandas 3 ; formats de tables (Delta Lake, Iceberg), lakehouse ; DuckDB qui déborde sur disque.
- [ ] **#60** **[P1]** Slides `:103-104` « jusqu'à 87 % moins d'espace, 34x plus rapide » sans source, absent des chapitres : citer ou retirer.
- [ ] **#61** **[P2]** Titres : « Partie 1 » en `#`, « Partie 2 » en `##`, `## Application 3 {.smaller}` orphelin avant « Partie 3a », « Part 3a » avant « Part 3 », pas de numérotation de puces en 3a.
- [ ] **#62** **[P2]** Typos slides FR : `:37` « Nécessiter de fixer », `:24` « A l'origine », `:28` « 80's », `:19` « Evolutions », `:41` « … » parasite.
- [ ] **#9.6** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/big-data.qmd` et EN (1 chacun) ; slides `big-data.qmd` (7).

---

## PR `portability`

Fichiers : `chapters/portability.qmd` (1191 lignes), `chapters/en/portability.qmd` (existe, 970 lignes), `slides/sections/portability.qmd` et `en/`. **PR structurante : à faire avant les autres chapitres techniques.**

- [ ] **#63** **[P0]** Le chapitre n'enseigne que venv, conda et `pip freeze`, alors que les slides, le fil rouge (`_appli11_uv.qmd`, `_appli13.qmd`) et `TODO.md` utilisent `uv`. Zéro occurrence de `uv` dans le chapitre FR et EN. `:130, :150` « pip+venv simplicité, conda fiabilité », « nous utilisons plutôt venv » contredisent le cours. Réécrire autour de `pyproject.toml`, `uv.lock`, `uv sync --frozen`, du compromis d'épinglage de versions (slide « Faire évoluer les versions »). Garder venv et conda en contexte (`:124-128` note conda / mamba datée).
- [ ] **#64** **[P0]** `:906`, slide `:148` `FROM ubuntu:20.04` (fin de vie) avec pip système ; le fil rouge utilise `astral/uv:python3.13-trixie-slim` (`_appli13.qmd:26`).
- [ ] **#65** **[P0]** `:1172` `USER <username>` « création d'un utilisateur non root » : `USER` ne crée rien (`useradd` / `adduser`). C'est la seule mention du non-root et elle n'est jamais exercée.
- [ ] **#66** **[P0]** `:1077,1103` texte « ouvrir `localhost:5000` » mais `-p 8000:5000`.
- [ ] **#67** **[P0]** Slides `:95` (FR et EN) `pyproject.yaml` → `pyproject.toml`.
- [ ] **#68** **[P1]** Dockerfile de production à ajouter : multi-stage, `uv sync --frozen --no-dev`, ordre des `COPY` pour le cache, utilisateur non root, `HEALTHCHECK`, `.dockerignore`, tag ou digest épinglé, pas de secrets dans `ENV` / `ARG`. Podman et conteneurs rootless, BuildKit par défaut, GHCR à côté de DockerHub, analyse d'images et audit de dépendances (`pip-audit`, supply chain).
- [ ] **#69** **[P1]** `:887` `Flask==2.1.1` (ancien, vulnérable) ; `:940` `python:3.9-slim-buster` (Python 3.9 en fin de vie, Debian buster archivé) → `python:3.13-slim`.
- [ ] **#70** **[P1]** `:979-997, :1031` sorties du constructeur historique (« Sending build context… », « Step 1/8 ») alors que BuildKit est le défaut ; le 2e journal a 10 étapes et une ligne `ENV DEBIAN_FRONTEND` absente du Dockerfile montré, le 1er dit 8 étapes pour 9 instructions.
- [ ] **#71** **[P1]** `:810` (EN ~`:636`) Play with Docker présenté comme repli, alors que le fil rouge utilise Codespaces ; slide `:137` aussi.
- [ ] **#72** **[P1]** Slide `:67` « Limites : dépendance à la version système de Python » n'est pas une limite de `venv` + `pip` : venv ne sait pas installer une version de Python.
- [ ] **#73** **[P1]** `:207-222, :346, :450` exemples datés (Python 3.9.7 / 3.11, pip 23.x, scikit-learn 1.4, `python3.8`) ; `:114` « wheels pré-compilées des librairies système » → binaires précompilés des paquets.
- [ ] **#74** **[P2]** `:1169` `ADD` « globalement même rôle que COPY » : préférer `COPY`. `:1176` « seconde aide-mémoire pour les commandes Linux » : ce sont des commandes Docker.
- [ ] **#75** **[P2]** Typos : `:29` « que qu'en l'état », `:154` et `:275` titres en double, `:639` `</details>` en trop, `:767` « on ve pas », `:895` « image image », `:1171` « conteuneur », `:83` « reproductiblité », `:140` « afficionados », `:1103` « l'occurence » ; slides `:44` « Constuire », `:53` et `:84` « intepréteur » / « interpéteur », `:95` « maj », `:92` double espace, `:110` espace final.
- [ ] **#9.7** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/portability.qmd` et EN (1 chacun) ; slides `portability.qmd` (2).

---

## PR `deployment`

Fichiers : `chapters/deployment.qmd` (**page « en construction »**, bloc commenté de 500 lignes), `slides/sections/deployment.qmd` et `en/`. Pas de chapitre EN.

- [ ] **#76** **[P0]** Rédiger le chapitre (item `TODO.md`) à partir des slides : API (définition, REST, exemple `api-adresse`), Kubernetes (état déclaratif, Pod / Deployment / Service / Ingress, ConfigMaps et Secrets, sondes), CI/CD et anatomie d'un workflow GitHub Actions, GitOps / ArgoCD, **Helm** (item `TODO.md`), orchestration / DAG (seul sujet ayant du texte, dans le bloc commenté). Le bloc commenté est en partie périmé (workflow conda, `actions/checkout@v3`, `setup-python@v4`, pylint, Netlify, Hugo) : trier, ne rien réutiliser sans vérifier.
- [ ] **#77** **[P1]** Slides `:158-191` `docker/build-push-action@v5` en retard ; versions incohérentes avec le fil rouge (`checkout@v7`) ; envisager l'épinglage par SHA. `images: ensae-reproductibilite/api-titanic` et le lien `appli19b` sont des restes de l'exemple Titanic ; vérifier que `application-correction/blob/appli19b` existe encore (le dépôt est devenu `application-correction-admin`).
- [ ] **#78** **[P1]** Slides : clé `tags:` vide sous `push` (montrer `tags: ['v*']` ou retirer) ; les sorties « Slides » et « Site internet » de la CI pointent vers le même `publish.yaml` (`:148-149`).
- [ ] **#79** **[P1]** Absents : secrets (hygiène, OIDC, `permissions:`), cache CI, Helm / Kustomize, séparation du dépôt GitOps, Vault.
- [ ] **#80** **[P1]** Valider avant d'appliquer des manifestes générés (`kubeconform`, `--dry-run`) ; analyse d'images.
- [ ] **#9.8** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/deployment.qmd` (5 figures) ; slides `deployment.qmd` (3).

---

## PR `mlops`

Fichiers : `chapters/mlops.qmd`, `slides/sections/mlops.qmd` et `en/`. Pas de chapitre EN.

- [ ] **#81** **[P0]** `:165` commentaire HTML interne et `:172-175` TODO visibles (« Déployer sur Kubernetes (plutôt dans chap mise en prod ?) », « Batch vs real-time prediction ») : trancher et rédiger, ou retirer.
- [ ] **#82** **[P0]** `:183,197,242` chemins d'images sans extension (`/ML-model-lifecycle`, `/data-concept-drift`, `/mlops_lifecycle_complete`) alors que les fichiers sont des `.png` : **à vérifier au rendu**. Les références `@fig-model-lifecycle` (`:183`, `:221`) en dépendent.
- [ ] **#83** **[P1]** `:333-336` quatre « stages » (expérimental, évaluation, production, archivé) : dépréciés depuis MLflow 2.9 ; le chapitre dit lui-même « tags et alias » (`:329`). Enseigner les alias (`@champion`) et `models:/nom@alias`.
- [ ] **#84** **[P1]** `:316` URI `runs:/d16076a3...` sans chemin d'artefact (`runs:/<id>/model`) et identifiant tronqué.
- [ ] **#85** **[P1]** `:249` MLflow et BentoML cités comme outils « pour orchestrer des tâches et des pipelines » : ce ne sont pas des orchestrateurs. `:262-276` MLflow Projects est une fonctionnalité de niche et l'arbre mélange `MLmodel`, `conda.yaml`, `python_env.yaml` : simplifier ou retirer. `:169` « relativement récente et pas encore tout à fait mature » : daté.
- [ ] **#86** **[P1]** Absents : outils de monitoring concrets (Evidently, Prometheus, Grafana : la slide « Comment surveiller » n'en cite aucun), options de serving (KServe, BentoML, vLLM, `mlflow models serve`), versionnement des données et des modèles (DVC), feature stores, CI pour modèles (portes de validation), LLMOps (traçage, évaluation, versionnement de prompts : MLflow GenAI, Langfuse), signature et sécurité des modèles (pickle).
- [ ] **#87** **[P1]** Slides `:113` (FR et EN) `[martinfowler.com](martinfowler.com)` : lien relatif cassé.
- [ ] **#88** **[P2]** `:124` « enregister ».
- [ ] **#9.9** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/mlops.qmd` (5 figures) ; slides `mlops.qmd` (2).

---

## PR `application` (fil rouge)

Fichiers : `chapters/application.qmd`, `chapters/applications/_appli*.qmd` (36 fichiers), `_checkpoints.yml`, `overwrite.sh`, `init.sh`, `code/`, `_extensions/checkpoint/`. **Chaque modification se reporte dans `application-correction-admin` (et inversement), jamais de tag créé ou poussé sans accord.** Probablement à découper en plusieurs PR : (a) étapes 0 à 9, (b) 10 à 16, (c) 17 à 22, (d) 23 à 29 et checkpoints.

### Cohérence de la chaîne et des checkpoints
- [ ] **#89** **[P0]** `_appli11_venv.qmd:3,45` checkpoint `appli11a` sans tag (seuls `appli11` et `appli12` existent), titre « 11b » : aligner titre, shortcode, `_checkpoints.yml` et tag.
- [ ] **#90** **[P0]** `application.qmd:642` / appli 11 : le chemin `venv` est sans issue (appli 12 `uv sync`, appli 13 `pyproject.toml`, etc. supposent `uv`). Retirer l'onglet, ou en faire une annexe qui se termine par `uv`. C'est aussi l'item `TODO.md` « uv à la place de venv ».
- [ ] **#91** **[P0]** `_appli25.qmd:2` étape « optionnelle » alors que 26 à 28 dépendent de `search_hyperparameters`, `--cv`, `rmse_cv`, tag `v0.0.2`, `PARAM_GRID` (`_appli28.qmd:17-25`) : la rendre obligatoire, ou prévoir un checkpoint court.
- [ ] **#92** **[P0]** `_appli22a.qmd:6` « créer un dépôt `application-deployment` » vs `_checkpoints.yml` « forker » : choisir le fork (les tags GitOps arrivent avec).
- [ ] **#93** **[P0]** `application.qmd:82` promet de « sauvegarder votre avancée dans un tag » mais `overwrite.sh` ne fait que `git stash -u`, `checkout -B main`, `reset --hard` : ajouter un tag de sauvegarde avant le reset, ou corriger le texte.
- [ ] **#94** **[P1]** `_appli10.qmd:8-17` utilise `uv` (init, add, build) avant son introduction à l'appli 11 : encadré « admis », ou déplacer l'appli 10 après la 11. Viole la règle de la chaîne.
- [ ] **#95** **[P2]** Noms de fichiers et ressources : `code/appli17_*.py` inclus par 18 et 19 (renommer), orphelins `code/appli25_*_part1.py` et `code/appli26_*.py`, ids DOM en double (`application.qmd:579` et `:628`, `pre-appli10`), deux boîtes `appli13` consécutives (`:705` et `:744`), `figures/argo_appli20a.png` et `pipeline_llm_appli27` (anciens numéros), tags distants obsolètes (`appli19a`, `19b`, `20a`, `20b`, `22`), aucun shortcode pour `appli29` ni les tags `*_llm`.

### Cohérence avec la correction (à vérifier contre `src/` et `gitops/`)
- [ ] **#96** **[P1]** `_appli13.qmd:34,93` `COPY pyproject.toml` sans `uv.lock` : `COPY pyproject.toml uv.lock ./` + `uv sync --locked`, et en faire un point pédagogique. `:57` taille d'image `978MB` probablement périmée. `:118` « Par besoin de refaire » → « Pour éviter de refaire ».
- [ ] **#97** **[P1]** `_appli20.qmd:23` `CMD ["./app/run.sh"]` vs correction `["bash","-c","./app/run.sh"]` ; `:4` « script `app/run.sh` à la racine du projet » ambigu.
- [ ] **#98** **[P1]** `_appli10.qmd:33,44` `duckdb>=1.5.6` et `uv_build>=0.12.5` vs `duckdb>=2.0.0` dans la correction ; `pyarrow` listé mais absent du `pyproject.toml` du tag `appli13`.
- [ ] **#99** **[P1]** `_appli14.qmd:18` CI `pylint --fail-under=5` alors que l'appli 2 et `TODO.md` (case « pre-commit » cochée) recommandent Ruff / pre-commit : passer à `uv run ruff check`. Numérotation 1, 3, 4, 5. Parle de tests alors que l'appli 9 (tests) est optionnelle.

### Valeurs en dur et placeholders
- [ ] **#100** **[P1]** `lgaliana` : `_appli18.qmd:132`, `_appli25.qmd:126`, `_appli27.qmd:97`, `code/appli17_api_main.py:22`, `code/appli25_api_main.py:10`, `_appli29.qmd:169` ; `linogaliana` : `_appli28b.qmd:66`.
- [ ] **#101** **[P1]** Quatre conventions de placeholders (`votre_compte_docker_hub` en 20 / 21, `username_dockerhub` en 22b / 25, `<your_github_username>` et `<your_sspcloud_username>` en 22a, `<DOCKERHUB_USERNAME>` en 27 / 28) : seules les formes du script `overwrite.sh` (`<GITHUB_USERNAME>`, `<DOCKERHUB_USERNAME>`, `<SSPCLOUD_USERNAME>`, `<APP_NAME>`) sont détectées. Unifier.

### Pédagogie et découpage
- [ ] **#102** **[P1]** Étape 8d trop grosse (DuckDB, `check_*`, bbox Filosofi, nettoyage, `.gitignore`) ; étape 18 aussi (cinq sous-étapes avec solutions complètes) : la scinder en 18a, 18b, 18c.
- [ ] **#103** **[P1]** `_appli16b.qmd` : deux sections « Application 16b » (`:3` et `:45`), renommer la seconde 16c.
- [ ] **#104** **[P1]** `_appli8b` : l'onglet « Pyarrow et s3fs » n'utilise pas `s3fs` ; `pa.fs` demande `import pyarrow.fs`.
- [ ] **#105** **[P1]** Robustesse à l'IA (les consignes sont collables dans un LLM) :
  1. question de compréhension par étape, répondable seulement à partir des sorties de l'élève (« Quel est le SHA de l'image dans le pod ? ») ;
  2. « point de preuve » par checkpoint (`docker images`, URL d'un run Actions, `argocd app get`) ;
  3. variantes par élève (bucket, nom d'appli, grille d'hyperparamètres) ;
  4. explication écrite de l'erreur avant d'ouvrir l'indice ;
  5. revue de PR orale courte sur une étape tirée au sort (dépend de la décision « évaluation »).

### Items `TODO.md` à terminer
- [ ] **#106** Script de checkpoint : `overwrite.sh` fait déjà `checkout -B main` + reset. Reste une branche dérivée (`git switch -c work-appliN`) et les `branches:` de `docker.yaml` (`main`, `dev`). `git push` ne pousse que la branche courante ; le vrai risque est `git push --tags` (voir ci-dessous).
- [ ] **#107** Lister à chaque checkpoint les modifications à appliquer (bucket S3, compte DockerHub, etc.).
- [ ] **#108** Modèle sur S3 : l'appli 27 passe déjà par le registre MLflow, reformuler l'item.
- [ ] **#109** Noms `dvf-xxx` : renommer l'`Application` ArgoCD (`ensae-mlops` → `dvf-argocd`, `_appli22a.qmd:14`), et les secrets (`api-jeton` → `dvf-api-jeton`, `mlflow-secrets` → `dvf-mlflow-secrets`).
- [ ] **#110** Ruff dans `[tool]` : seul `extend-exclude` est défini (`_appli11_uv.qmd:23`), ajouter `select` et `line-length`.
- [ ] **#111** Helm et Vault restent à écrire (voir aussi PR `deployment`).

### Outillage et API
- [ ] **#112** **[P2]** `_appli22b.qmd:32-52` actions Docker `@v3`, `@v5`, `@v5` vs `checkout@v7` et `deploy-pages@v5` à l'appli 23 : aligner ; `setup-qemu` inutile.
- [ ] **#113** **[P2]** `_appli15.qmd:28` `uvx pre-commit install` inscrit dans le hook un chemin d'environnement temporaire : `uv tool install pre-commit` ou `uv add --dev pre-commit` + `uv run`.
- [ ] **#114** **[P2]** `git push --tags` (appli 22b, 25, 27, 28) pousse aussi les tags `appliN` du fork : `git push origin vX`.
- [ ] **#115** **[P2]** `_extensions/checkpoint/checkpoint.lua` et `_appli0.qmd:112` : `version=2.1.24` en dur. `init.sh` désinstalle `flake8` mais règle encore `flake8.args`. Bloc `{.python}` de `_appli0.qmd:66` qui est du bash.
- [ ] **#116** **[P2]** `_appli21.qmd:71-75` `cors-allow-origin: "*"` avec `allow-credentials: "true"` est rejeté par les navigateurs. `ingress-nginx` serait en fin de support (annoncée pour mars 2026) : **à vérifier**, et signaler si le SSP Cloud migre.
- [ ] **#117** **[P2]** `_appli22a.qmd:10` `source-line-numbers="8-9,13"` → `"8-10,13"` (4 annotations).
- [ ] **#118** **[P2]** Versions de Python hétérogènes : 3.13 (Docker, `requires-python`), `--python 3.12` (`_appli11_uv.qmd`), `python3.10` (`_appli11_venv.qmd`).
- [ ] **#119** **[P2]** Scories : `</details>` orphelin et étapes 1 et 3 redondantes (`uv init` deux fois) dans `_appli11_uv.qmd`, notes `[^pythonversion2]`, `[^pydantic]` (`_appli4`), `[^init]` (`_appli10`) non référencées ; `_appli3.qmd` « ci-dessus 👆️ » sans exemple visible ; `_appli2.qmd:5` `ruff check` présenté comme formatter.
- [ ] **#120** **[P2]** Typos : `_appli0.qmd:38` « ce lancer » (→ se lancer), `:47` « Clôner » ; `_appli10.qmd:11` « crée » (→ créé), `:52` « aborescence » ; « embarasser » (`_appli11_*`) ; `_appli21.qmd:93` « l'URL auquel » ; `_appli29.qmd:385` « Enregister ».
- [ ] **#9.10** **[P2]** Texte alternatif : rédiger un alt-text descriptif pour chaque figure (`![description](...)` ou `fig-alt`) : `chapters/application.qmd` (7 figures) et `chapters/applications/_appli*.qmd` (à recenser).

---

## PR `parcours`

Fichiers : `chapters/evaluation.qmd`, `chapters/galerie.qmd`, `chapters/galerie/projets.yml`, `scripts/galerie.py`, `chapters/galerie/galerie.ejs`, slides `introduction.qmd:194-199` et `en/`, `chapters/introduction.qmd` (section « Modalités pratiques »). **Les parcours doivent être complètement revisités** ; à traiter avec l'utilisateur, après la décision n° 1 (évaluation) et avant les PR `evaluation` et `galerie`, qui en dépendent.

- [ ] **#121** **[P0]** Redéfinir l'ensemble des parcours (nombre, contenu, objectifs) : 4 dans les slides, 3 dans `evaluation.qmd` et `galerie.qmd`, 4 dans `projets.yml` (parcours « Publication »).
- [ ] **#122** **[P0]** Aligner partout une fois la refonte faite : slides FR et EN, chapitre `introduction`, `evaluation.qmd`, `galerie.qmd`, `projets.yml` et le script de galerie.
- [ ] **#123** **[P1]** Articuler les parcours avec la décision « évaluation » (soutenance, politique d'usage de l'IA, revue de code) et avec les chapitres révisés (`uv`, Ruff, etc.).
- [ ] **#124** **[P1]** Traduction EN reportée, comme pour les autres PR.

---

## PR `evaluation`

Fichiers : `chapters/evaluation.qmd` (FR seulement), slides `introduction.qmd:194-199`.

- [ ] **#125** **[P0]** `:106` et `:111` se contredisent (« idéalement un projet d'un cours précédent » vs données qui ne doivent pas venir d'un cours précédent).
- [ ] **#126** **[P1]** `:123,125,128` `requirements.txt` / `environment.yml`, « linter et/ou formatter », `cookiecutter` : aligner sur `pyproject.toml` + `uv`, Ruff, et sur ce qu'enseignent les chapitres révisés.
- [ ] **#127** **[P1]** Soutenance orale (slides `:197-199`) absente du chapitre ; **politique d'usage de l'IA** à écrire (autorisé, à déclarer, ce que vérifie la soutenance) ; trancher la revue de code (décision n° 1).

---

## PR `galerie`

Fichiers : `chapters/galerie.qmd`, `chapters/galerie/projets.yml`, `scripts/galerie.py`, `chapters/galerie/galerie.ejs`.

- [ ] **#128** **[P2]** Relire les liens de la galerie (non vérifiés par l'audit).
