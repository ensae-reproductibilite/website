# Plan d'amélioration du cours, par chapitre (audit du 2026-12-19)

Objectif : amener le cours au niveau des standards qu'il enseigne, sans contrainte de calendrier. Le plan est organisé **par chapitre** : chaque section est conçue pour être une PR de reprise du chapitre (FR, slides FR/EN associées, traduction EN du chapitre). Complète `TODO.md`.

Légende : **[P0]** faux ou cassé, **[P1]** périmé ou incohérent, **[P2]** finition. Les chemins sont relatifs à la racine du dépôt.

## Réserves sur la méthode

- Aucun rendu Quarto n'a été lancé. Points à vérifier par `uv run quarto render --cache` sur les deux profils (`fr`, `en`) : chemins d'images sans extension dans `mlops.qmd`, filtre DuckDB `DEPT IN ('11','31','34')`, fusion de la liste `render` par le profil EN, ancres des iframes.
- Les dépôts frères (`application-correction-admin`, `application`, `application-deployment`) n'étaient pas disponibles localement. L'audit du fil rouge a comparé aux tags GitHub publics, sans lire `src/` ni `gitops/`. Tout ce qui touche à « la correction » est à confirmer.
- Vérifiés directement dans les fichiers : `requires-python >=3.14`, `actions/checkout@v4`, lien tidyverse tronqué, URLs jsonformatter avec backticks, ancre `#/git-rappels`, `pyproject.yaml` dans les slides, `FROM ubuntu:20.04`.

## Décisions à prendre avant de lancer les PR

1. **Évaluation** : soutenance orale, deux modes avec / sans IA, ou format actuel avec politique d'usage de l'IA explicite ? Garder ou remplacer la revue de code (surtout générée) ? Conditionne la PR `evaluation` et la PR `introduction`.
2. **Qualité du code** : Ruff seul, ou Ruff + vérificateur de types (mypy, pyright ou ty) ? Conditionne la PR `code-quality` et l'appli 14 / 15.
3. **Menu EN** : en attendant les traductions, masquer les pages non traduites du menu EN (recommandé) ou les laisser renvoyer vers le français ?

## Ordre conseillé des PR (dépendances)

1. `infra` (CI, build, menu EN) : rend les rendus fiables pour toutes les autres PR.
2. `portability` (outillage `uv`, Dockerfile) : le reste du cours doit s'y aligner.
3. `code-quality`, `projects-architecture`, puis `git`, `yaml101`, `linux101`, `introduction`.
4. `big-data`, `deployment`, `mlops`.
5. `application` (fil rouge), en dernier côté FR, car il dépend des choix des chapitres précédents et des corrections.
6. `evaluation`, `galerie`.
7. Traductions EN des chapitres restants, après stabilisation du FR de chacun ; `application` EN en tout dernier.

Règles communes à toutes les PR : tout changement FR est reflété en EN ou signalé comme non traduit ; la slide associée (`slides/sections/X.qmd` et `slides/sections/en/X.qmd`) reste cohérente avec le chapitre ; toute modification d'une étape du fil rouge est reportée dans `application-correction-admin` (demander avant de toucher aux dépôts frères ou aux tags).

---

## PR `infra` : build, CI, performance, menu EN

Fichiers : `_quarto*.yml`, `.github/workflows/publish.yaml`, `pyproject.toml`, `static/`, `dev-scripts/`, `chapters/references.bib`, `README.md`.

- [ ] **[P0]** Vérifier que le profil EN construit bien `chapters/en/` (la liste `render` de `_quarto.yml` exclut `!chapters/en/`, les profils la fusionnent peut-être mal) et que `_site/en` se retrouve dans le site publié.
- [ ] **[P0]** Menu EN (`_quarto-en.yml:40,42`, lignes git / linux101 / yaml101 / deployment / mlops / application / evaluation / galerie) : masquer les pages non traduites, ou les marquer.
- [ ] **[P1]** `publish.yaml` : `actions/checkout@v4` → version actuelle, ajouter `permissions:`, `enable-cache` sur `setup-uv`, épingler la version de Quarto, renommer le workflow (« Publish slides » publie tout le site), vérifier le `cp -rnv static/. _site/` hérité par le profil EN.
- [ ] **[P1]** `pyproject.toml` : `requires-python >=3.14` (coût d'installation en CI), description placeholder « Add your description here », `quarto` non déclaré comme dépendance alors que la CI fait `uv run quarto`.
- [ ] **[P2]** Images : `static/` pèse 30 Mo. `checkpoint.jpg` 6,1 Mo ; `army`, `penguin`, `whale`, `polar`, `snake`, `rocket`, `box`, `kid` de 1,4 à 2,2 Mo ; `structure.png` et `projects-architecture.png` de même taille (doublon probable) ; `minio-s3.png`, `babypython.png`. `chapters/applications/figures/rendre_public_fichier_s3.mp4` pèse 15,7 Mo (ré-encoder, `preload="none"`). `dev-scripts/compress.py` existe mais n'est pas branché.
- [ ] **[P2]** `references.bib` : `giebler2019leveraging` non cité. Les `@v5`-like dans le texte, à mettre entre backticks (avertissements citeproc).
- [ ] **[P2]** `conclusion.qmd` n'est inclus dans aucun deck (`slides/index*.qmd`) : intentionnel ?
- [ ] **[P2]** Passe orthographe globale FR et EN avec un correcteur (en complément des fautes listées par chapitre).
- [ ] **[P2]** Mécanisme commun des iframes de slides (concerne tous les chapitres) : le HTML rendu est collé dans chaque `.qmd` (bouton « Copy » parasite). Remplacer par un `<iframe>` simple ou un shortcode, avec `loading="lazy"`, `title` et URL relative plutôt que la production codée en dur. À faire une fois, avant les PR de chapitres.
- [ ] **[P2]** `chapters/*.qmd` : texte alternatif vide `![]()` sur presque toutes les figures ; traiter chapitre par chapitre dans chaque PR.
- [ ] Hors dépôt : `TODO.md` à mettre à jour (cases cochées trop tôt ou à reformuler, voir PR `application`).

---

## PR `introduction`

Fichiers : `chapters/introduction.qmd`, `chapters/en/introduction.qmd` (existe), `slides/sections/{intro-part1,intro-part2,introduction}.qmd` et `en/`.

- [ ] **[P0]** Nombre de parcours incohérent : 4 dans les slides (`introduction.qmd:194`, EN `:147-152`), 3 dans `evaluation.qmd` et `galerie.qmd`. Trancher puis corriger partout (parcours « Publication » dans `projets.yml`).
- [ ] **[P0]** `chapters/introduction.qmd:245`, EN `:165` : lien vers `/chapters/` au lieu de `/chapters/application.qmd`.
- [ ] **[P0]** `slides/sections/introduction.qmd:91` et EN : lien `chapters/linux-101.html` → `linux101.html`.
- [ ] **[P1]** Contenu dans les slides mais pas dans le chapitre : statistiques du « mur de la production » (`intro-part2.qmd:16-20`), LLMOps comme partie du cours (`introduction.qmd:163`), définitions DataOps / MLOps, « Plan de la partie ». Le chapitre s'arrête à MLOps.
- [ ] **[P1]** Ajouter une partie sur l'IA : pourquoi les standards comptent davantage quand le code est généré. Dépend de la décision « évaluation ».
- [ ] **[P2]** Typos : `:28` « scientique », `:207` « résultas », `:139` « compétitif » (→ compétitifs), `:151` « s'adresse » (→ s'adressent), `:115` « mise en oeuvre » (œ cohérent).
- [ ] **[P2]** `slides/sections/en/introduction.qmd` a une ligne de plus que le FR : diff à faire.
- [ ] **Traduction EN** : chapitre déjà traduit ; mettre à jour après les points ci-dessus.

---

## PR `linux101`

Fichiers : `chapters/linux101.qmd` (pas de slides dédiées, pas de version EN).

- [ ] **[P0]** `:39` lien Katacoda (arrêté en 2022, renvoie 403) : remplacer par un bac à sable actif (Codespaces ou terminal Onyxia) ou supprimer.
- [ ] **[P0]** `:51-52` placeholders `(XXXXXXXX)` / `(XXXXXX)` à relier à `/chapters/portability.qmd`.
- [ ] **[P0]** `:283-293` exemple de script incohérent : exécuté avec `section2 chapitre3`, vérifié avec `ls formation/section1/chapitre2/`, sortie `text.txt` au lieu de `test.txt`, chemin absolu `/home/coder/work/formation`.
- [ ] **[P1]** `:342-344` sortie `apt update` Debian `bullseye` ; `:301` choisir et nommer une version actuelle (`bookworm` ou `trixie`).
- [ ] **[P1]** `:119` avertir que `rm -r` et `cp -R` sont irréversibles ; ajouter une section sur la lecture d'une commande avant de la coller (`sudo`, `rm -rf`), pertinente avec les assistants IA.
- [ ] **[P2]** Alt-text et orthographe ; vérifier l'alignement avec la slide d'intro qui renvoie au chapitre.
- [ ] **Traduction EN** : à faire (chapitre absent de `chapters/en/`). Pas de slides dédiées.

---

## PR `git`

Fichiers : `chapters/git.qmd`, `slides/sections/git.qmd` et `en/` (slides EN existent).

- [ ] **[P0]** `:12,17` ancre `#/git-rappels` → `#/le-travail-collaboratif-avec-git`.
- [ ] **[P0]** `:182` shortcode Hugo `{{< ref "/content/deployment.md" >}}` → `[mise en production](/chapters/deployment.qmd)`.
- [ ] **[P0]** `:121,125` « Git calcule les différences… » contredit `:200` (commit = instantané). Dire : instantanés, diffs calculés à l'affichage et à la fusion, binaires qui gonflent le dépôt.
- [ ] **[P1]** `master` → `main` partout (`:198,207,216,230,240,242,292,310,316,324`) et dans les sorties `git log` / `git branch`.
- [ ] **[P1]** `:260` « ne pas fusionner manuellement en local » vs `:316` `git merge master` : réconcilier ; montrer `git fetch` + `git merge origin/main`, mentionner `rebase` et « Rebase and merge » (`:323`).
- [ ] **[P1]** `:87-88` authentification : seul le jeton HTTPS est présenté. Ajouter SSH, jetons fine-grained, `gh auth login`, credential helpers, `git config user.name/email`, et rappeler que le mot de passe est supprimé depuis 2021.
- [ ] **[P1]** `:292-294` rôles et protection de branche « réservés aux organisations payantes » : périmé. Ajouter règles de branche, CODEOWNERS, status checks requis, lien vers la CI.
- [ ] **[P1]** `:171-172` « à l'impératif » mais le bon exemple est nominal et le mauvais impératif. Corriger l'exemple, mentionner les conventional commits (déjà dans les slides, absents du chapitre). 72 caractères est la limite haute, 50 la cible.
- [ ] **[P1]** `:123,133,137` rien sur les `.ipynb` (sorties, diffs bruyants : `nbstripout`, `jupytext`), ni sur un secret ou `.env` déjà commité (`git rm --cached`, réécriture d'historique, rotation de la clé, secret scanning / push protection), ni sur la limite de 100 Mo, Git LFS, DVC.
- [ ] **[P1]** `:107-111` `Jupyter-git` → `jupyterlab-git` ; ajouter la vue Source Control de VS Code et `gh` ; `git checkout` → `git switch` / `git restore` (`:242,245,315`).
- [ ] **[P1]** Ajouter une section « commits d'un agent » : relire le diff, petits commits atomiques, trailer `Co-authored-by`, `.gitignore` avant la première session, fichiers d'instructions (`AGENTS.md`).
- [ ] **[P2]** Typos : `:56` « En principe… hégémonique » (« En pratique ? »), « les application », `:75` « intéragissant », `:77` « vous pouvez utilisez », `:137` « reproductiblité », `:143` « des les regénérer », `:149` « initialité », `:179` « régulièreemnt », `:252` « impacer », `:256` « réconcillier », `:264` « Rappellons », `:292` « porjet », `:298` « quite à », `:340` « contributer » et « couteuse », `:157` « ficher/dossier ».
- [ ] **Traduction EN** : à faire. Slides EN existent et sont synchronisées.

---

## PR `yaml101`

Fichiers : `chapters/yaml101.qmd`, `slides/sections/yaml101.qmd` et `en/`.

- [ ] **[P0]** `:89` URLs jsonformatter avec backticks (les slides ont les bonnes URLs).
- [ ] **[P0]** `:169` « GitHub Actions repose sur la spécification Mustache » : faux, à retirer.
- [ ] **[P0]** Manifeste K8s sans `apiVersion` et `value: true` invalide (env attend une chaîne) : chapitre `:75-85,151-165` et slides `:40-51,95-110`. Corriger les deux, expliquer le typage YAML ; `:255` écrit `False`, que `yaml.dump` sérialise en booléen.
- [ ] **[P1]** Le lien `yamllint.com` dans les slides est l'outil en ligne : nommer aussi le paquet `yamllint`. Ajouter les pièges YAML 1.1 (`yes`/`no`/`on`, « problème de la Norvège »), les ancres, et la validation avant application (`kubeconform`, `kubectl apply --dry-run`), surtout pour du YAML généré.
- [ ] **[P2]** `:10` `eval: true` alors que la règle du projet est `eval: false` (le rendu écrit `api-deployment.yaml` dans le dépôt) ; `yaml.dump` trie les clés par défaut.
- [ ] **[P2]** Typos : `:137` « un certains nombres », `:225` « tout a long » ; slides `:60` « prône » (→ sujet aux erreurs), `:15` indentation à un espace vs « 2 espaces » sur la slide suivante.
- [ ] **Traduction EN** : à faire. Slides EN existent.

---

## PR `code-quality`

Fichiers : `chapters/code-quality.qmd`, `chapters/en/code-quality.qmd` (existe, 390 lignes vs 719), `slides/sections/code-quality.qmd` et `en/`.

- [ ] **[P0]** `:83`, EN `:61` URL tidyverse tronquée (`/googl`).
- [ ] **[P0]** `:502`, EN `:328` indice « colonnes `e` et `g` » alors que le jeu n'a que a–f.
- [ ] **[P0]** ~`:662` `def calcul_moyenne(...) -> pd.DataFrame` renvoie un scalaire : `-> float`.
- [ ] **[P1]** Outillage : remplacer Pylint + Black (`pip install pylint`, `:213-256` et slides `:30-36`) par Ruff (`uv add --dev ruff`, `ruff check`, `ruff format`) ; Pylint en option. Le chapitre décrit mal Ruff (« intègre des diagnostics à Black »). Ajouter pre-commit, CI et (selon la décision) un vérificateur de types. La section sur les type hints s'arrête à « indicatif ».
- [ ] **[P1]** Notes sur les environnements (`:340-344`, EN `:221`) : uniquement `requirements.txt` et conda ; aligner sur `pyproject.toml` + `uv` (voir PR `portability`).
- [ ] **[P1]** `fix_missing` modifie son entrée et `df['a'] = fix_missing(df['a'])` est signalé par pandas : utiliser `x.replace(-99, np.nan)` ou `x.mask(x == -99)`.
- [ ] **[P1]** « monades » (`:328`, EN `:223`) est un terme mal employé ; note sur R (« Python bien plus fiable que R ») exagérée.
- [ ] **[P1]** Ajouter l'ère de l'IA : revue de diffs générés (PR petites, tests exigés, secrets), `README` / `AGENTS.md` comme documentation lue par les agents, tests comme spécification donnée à l'assistant. Nuancer « Git ne sait pas diffé les notebooks » (`jupytext`, `nbstripout`, `marimo`).
- [ ] **[P2]** Typos : « recontre » (note FR 2), « formater » (`:244`), « guidestyle » (EN `:107`), `description-en` encore en français, « Thanks _ChatGPT_ » (EN `:257`).
- **Traduction EN, à compléter** :
  - [ ] **[P0]** principe 3 « (auto-)documenter son code » absent (docstrings minimum / bon / idéal, type hints, programmation lettrée, Knuth) ;
  - [ ] **[P0]** Zen de Python tronqué par `...` ;
  - [ ] exemple progressif plus court qu'en FR ;
  - [ ] mettre l'EN à niveau après les modifications ci-dessus.

---

## PR `projects-architecture`

Fichiers : `chapters/projects-architecture.qmd`, `chapters/en/projects-architecture.qmd` (existe, partiellement en français), `slides/sections/projects-architecture.qmd` et `en/`.

- [ ] **[P0]** `:36` (EN ~`:30`) le lien « voir chapitre dédié » de Git pointe vers `application.qmd` : `/chapters/git.qmd`.
- [ ] **[P0]** Test unitaire : `def test_erreur` sans corps (erreur de syntaxe), sortie « Ran 1 test » pour 3 tests, exemple uniquement `unittest` ; passer à `pytest`.
- [ ] **[P1]** Outillage obsolète : `pip install cookiecutter` (`:222`), `setup.py`, `tox.ini` (`:254-257`). Arbre cookiecutter-data-science v1 (`setup.py`, `requirements.txt`, Sphinx) et commande `cookiecutter https://github.com/drivendata/...` ; la v2 utilise `ccds` et `pyproject.toml`. Vérifier l'arbre, mentionner `copier`, backends de build (`uv_build`, hatchling, flit) et le layout `src`.
- [ ] **[P1]** Incohérence slides / chapitre : les slides montrent `notebooks/`, `reports/figures/`, `data/interim`, fichiers R ; le chapitre `output/`, `data/derived`, `src/report.qmd`, fichiers `.py`. Slides : « exploration = notebooks, industrialisation = package » ; chapitre : « préférer les scripts aux notebooks ». Aligner sur le message nuancé.
- [ ] **[P1]** Contenu seulement dans les slides : « chemins relatifs uniquement » (`:40`), figure `img/project-modularity.png` (2e niveau de structure). Contenu seulement dans le chapitre : secrets (`secrets.yaml` → variables d'environnement, `.env`, python-dotenv, coffre), tests, séparation code / données / environnement.
- [ ] **[P1]** `.gitlab-ci.yml` écrit `gitlab-ci.yml` (point manquant).
- [ ] **[P2]** Ajouter : un gabarit vérifié plutôt qu'un arbre généré, conventions (`pyproject.toml`, `src`, `tests/`).
- **Traduction EN, à compléter** :
  - [ ] **[P0]** blocs tests unitaires et « Transformer son projet en package » restés en français, placés en section 2 alors que le FR les met en section 3 ;
  - [ ] **[P0]** `~L255` placeholder `*(Identique au bloc ci-dessus – déjà internationalisé)*` à la place de l'arborescence cookiecutter ;
  - [ ] vérifier les doublons d'iframe.

---

## PR `big-data`

Fichiers : `chapters/big-data.qmd`, `chapters/en/big-data.qmd` (existe, restes de français), `slides/sections/big-data.qmd` et `en/`.

- [ ] **[P0]** ~`:441,541,554` requêtes DuckDB filtrées sur `DEPT IN ('11','31','34')` alors que `RPindividus_24.parquet` ne contient que la région 24 (départements 18, 28, 36) : résultat vide. Le code Arrow et la consigne utilisent 18/28/36, et la correction mélange `RPindividus.parquet` et `_24.parquet`. **À vérifier** puis unifier fichier et liste de départements.
- [ ] **[P0]** ~`:135-200` décorateur de benchmark : `math` non importé, `convert_size` mal indentée, `wrapper(return_output=False, *args, **kwargs)` fait de `return_output` un premier argument positionnel, exécute la fonction deux fois si `return_output=True`.
- [ ] **[P1]** `memory_profiler` n'est plus maintenu (`tracemalloc`, `memray`) ; `os.system("mc cp ...")` (`:128,151`) → `subprocess`, `requests` ou `curl` ; `:156` l'URL de `curl` est incomplète (`https://projet-formation/...`).
- [ ] **[P1]** Absents : Polars (évaluation lazy / streaming, alternative naturelle à pandas) ; `to_pandas()` et dtypes PyArrow / pandas 3 ; formats de tables (Delta Lake, Iceberg), lakehouse ; DuckDB qui déborde sur disque.
- [ ] **[P1]** Slides `:103-104` « jusqu'à 87 % moins d'espace, 34x plus rapide » sans source, absent des chapitres : citer ou retirer.
- [ ] **[P2]** Titres : « Partie 1 » en `#`, « Partie 2 » en `##`, `## Application 3 {.smaller}` orphelin avant « Partie 3a », « Part 3a » avant « Part 3 », pas de numérotation de puces en 3a.
- [ ] **[P2]** Typos slides FR : `:37` « Nécessiter de fixer », `:24` « A l'origine », `:28` « 80's », `:19` « Evolutions », `:41` « … » parasite.
- **Traduction EN, à compléter** : [ ] commentaires et `code-summary` encore en français (`:111-127`, `:240-243`, `:398-400`, `:477-479`), `:145` « Définir… » ; [ ] mettre à niveau après les modifications.

---

## PR `portability`

Fichiers : `chapters/portability.qmd` (1191 lignes), `chapters/en/portability.qmd` (existe, 970 lignes), `slides/sections/portability.qmd` et `en/`. **PR structurante : à faire avant les autres chapitres techniques.**

- [ ] **[P0]** Le chapitre n'enseigne que venv, conda et `pip freeze`, alors que les slides, le fil rouge (`_appli11_uv.qmd`, `_appli13.qmd`) et `TODO.md` utilisent `uv`. Zéro occurrence de `uv` dans le chapitre FR et EN. `:130, :150` « pip+venv simplicité, conda fiabilité », « nous utilisons plutôt venv » contredisent le cours. Réécrire autour de `pyproject.toml`, `uv.lock`, `uv sync --frozen`, du compromis d'épinglage de versions (slide « Faire évoluer les versions »). Garder venv et conda en contexte (`:124-128` note conda / mamba datée).
- [ ] **[P0]** `:906`, slide `:148` `FROM ubuntu:20.04` (fin de vie) avec pip système ; le fil rouge utilise `astral/uv:python3.13-trixie-slim` (`_appli13.qmd:26`).
- [ ] **[P0]** `:1172` `USER <username>` « création d'un utilisateur non root » : `USER` ne crée rien (`useradd` / `adduser`). C'est la seule mention du non-root et elle n'est jamais exercée.
- [ ] **[P0]** `:1077,1103` texte « ouvrir `localhost:5000` » mais `-p 8000:5000`.
- [ ] **[P0]** Slides `:95` (FR et EN) `pyproject.yaml` → `pyproject.toml`.
- [ ] **[P1]** Dockerfile de production à ajouter : multi-stage, `uv sync --frozen --no-dev`, ordre des `COPY` pour le cache, utilisateur non root, `HEALTHCHECK`, `.dockerignore`, tag ou digest épinglé, pas de secrets dans `ENV` / `ARG`. Podman et conteneurs rootless, BuildKit par défaut, GHCR à côté de DockerHub, analyse d'images et audit de dépendances (`pip-audit`, supply chain).
- [ ] **[P1]** `:887` `Flask==2.1.1` (ancien, vulnérable) ; `:940` `python:3.9-slim-buster` (Python 3.9 en fin de vie, Debian buster archivé) → `python:3.13-slim`.
- [ ] **[P1]** `:979-997, :1031` sorties du constructeur historique (« Sending build context… », « Step 1/8 ») alors que BuildKit est le défaut ; le 2e journal a 10 étapes et une ligne `ENV DEBIAN_FRONTEND` absente du Dockerfile montré, le 1er dit 8 étapes pour 9 instructions.
- [ ] **[P1]** `:810` (EN ~`:636`) Play with Docker présenté comme repli, alors que le fil rouge utilise Codespaces ; slide `:137` aussi.
- [ ] **[P1]** Slide `:67` « Limites : dépendance à la version système de Python » n'est pas une limite de `venv` + `pip` : venv ne sait pas installer une version de Python.
- [ ] **[P1]** `:207-222, :346, :450` exemples datés (Python 3.9.7 / 3.11, pip 23.x, scikit-learn 1.4, `python3.8`) ; `:114` « wheels pré-compilées des librairies système » → binaires précompilés des paquets.
- [ ] **[P2]** `:1169` `ADD` « globalement même rôle que COPY » : préférer `COPY`. `:1176` « seconde aide-mémoire pour les commandes Linux » : ce sont des commandes Docker.
- [ ] **[P2]** Typos : `:29` « que qu'en l'état », `:154` et `:275` titres en double, `:639` `</details>` en trop, `:767` « on ve pas », `:895` « image image », `:1171` « conteuneur », `:83` « reproductiblité », `:140` « afficionados », `:1103` « l'occurence » ; slides `:44` « Constuire », `:53` et `:84` « intepréteur » / « interpéteur », `:95` « maj », `:92` double espace, `:110` espace final.
- **Traduction EN, à compléter** : chapitre plus court que le FR (970 vs 1191 lignes) ; vérifier par diff les sections Dockerfile, journaux de build, `run` / `push` / `pull`, les deux aide-mémoire ; `en/portability.qmd:182`, `en/deployment.qmd:211` et `en/mlops.qmd:120` des slides renvoient vers le FR ; `docs.python.org/fr/` ; `:~677` lien vers `/chapters/deployment.html` sans version EN.

---

## PR `deployment`

Fichiers : `chapters/deployment.qmd` (**page « en construction »**, bloc commenté de 500 lignes), `slides/sections/deployment.qmd` et `en/`. Pas de chapitre EN.

- [ ] **[P0]** Rédiger le chapitre (item `TODO.md`) à partir des slides : API (définition, REST, exemple `api-adresse`), Kubernetes (état déclaratif, Pod / Deployment / Service / Ingress, ConfigMaps et Secrets, sondes), CI/CD et anatomie d'un workflow GitHub Actions, GitOps / ArgoCD, **Helm** (item `TODO.md`), orchestration / DAG (seul sujet ayant du texte, dans le bloc commenté). Le bloc commenté est en partie périmé (workflow conda, `actions/checkout@v3`, `setup-python@v4`, pylint, Netlify, Hugo) : trier, ne rien réutiliser sans vérifier.
- [ ] **[P1]** Slides `:158-191` `docker/build-push-action@v5` en retard ; versions incohérentes avec le fil rouge (`checkout@v7`) ; envisager l'épinglage par SHA. `images: ensae-reproductibilite/api-titanic` et le lien `appli19b` sont des restes de l'exemple Titanic ; vérifier que `application-correction/blob/appli19b` existe encore (le dépôt est devenu `application-correction-admin`).
- [ ] **[P1]** Slides : clé `tags:` vide sous `push` (montrer `tags: ['v*']` ou retirer) ; les sorties « Slides » et « Site internet » de la CI pointent vers le même `publish.yaml` (`:148-149`).
- [ ] **[P1]** Absents : secrets (hygiène, OIDC, `permissions:`), cache CI, Helm / Kustomize, séparation du dépôt GitOps, Vault.
- [ ] **[P1]** Valider avant d'appliquer des manifestes générés (`kubeconform`, `--dry-run`) ; analyse d'images.
- [ ] **[P1]** Slide `:~211` (EN) lien vers le FR de `application.html`.
- [ ] **Traduction EN** : chapitre à écrire en FR d'abord, puis à traduire. En attendant, masquer l'entrée du menu EN.

---

## PR `mlops`

Fichiers : `chapters/mlops.qmd`, `slides/sections/mlops.qmd` et `en/`. Pas de chapitre EN.

- [ ] **[P0]** `:165` commentaire HTML interne et `:172-175` TODO visibles (« Déployer sur Kubernetes (plutôt dans chap mise en prod ?) », « Batch vs real-time prediction ») : trancher et rédiger, ou retirer.
- [ ] **[P0]** `:183,197,242` chemins d'images sans extension (`/ML-model-lifecycle`, `/data-concept-drift`, `/mlops_lifecycle_complete`) alors que les fichiers sont des `.png` : **à vérifier au rendu**. Les références `@fig-model-lifecycle` (`:183`, `:221`) en dépendent.
- [ ] **[P1]** `:333-336` quatre « stages » (expérimental, évaluation, production, archivé) : dépréciés depuis MLflow 2.9 ; le chapitre dit lui-même « tags et alias » (`:329`). Enseigner les alias (`@champion`) et `models:/nom@alias`.
- [ ] **[P1]** `:316` URI `runs:/d16076a3...` sans chemin d'artefact (`runs:/<id>/model`) et identifiant tronqué.
- [ ] **[P1]** `:249` MLflow et BentoML cités comme outils « pour orchestrer des tâches et des pipelines » : ce ne sont pas des orchestrateurs. `:262-276` MLflow Projects est une fonctionnalité de niche et l'arbre mélange `MLmodel`, `conda.yaml`, `python_env.yaml` : simplifier ou retirer. `:169` « relativement récente et pas encore tout à fait mature » : daté.
- [ ] **[P1]** Absents : outils de monitoring concrets (Evidently, Prometheus, Grafana : la slide « Comment surveiller » n'en cite aucun), options de serving (KServe, BentoML, vLLM, `mlflow models serve`), versionnement des données et des modèles (DVC), feature stores, CI pour modèles (portes de validation), LLMOps (traçage, évaluation, versionnement de prompts : MLflow GenAI, Langfuse), signature et sécurité des modèles (pickle).
- [ ] **[P1]** Slides `:113` (FR et EN) `[martinfowler.com](martinfowler.com)` : lien relatif cassé.
- [ ] **[P2]** `:124` « enregister ».
- [ ] **[P2]** Slide `:120` (EN) lien vers le FR de `application.html`.
- [ ] **Traduction EN** : à faire (chapitre absent de `chapters/en/`).

---

## PR `application` (fil rouge)

Fichiers : `chapters/application.qmd`, `chapters/applications/_appli*.qmd` (36 fichiers), `_checkpoints.yml`, `overwrite.sh`, `init.sh`, `code/`, `_extensions/checkpoint/`. **Chaque modification se reporte dans `application-correction-admin` (et inversement), jamais de tag créé ou poussé sans accord.** Probablement à découper en plusieurs PR : (a) étapes 0 à 9, (b) 10 à 16, (c) 17 à 22, (d) 23 à 29 et checkpoints.

### Cohérence de la chaîne et des checkpoints
- [ ] **[P0]** `_appli11_venv.qmd:3,45` checkpoint `appli11a` sans tag (seuls `appli11` et `appli12` existent), titre « 11b » : aligner titre, shortcode, `_checkpoints.yml` et tag.
- [ ] **[P0]** `application.qmd:642` / appli 11 : le chemin `venv` est sans issue (appli 12 `uv sync`, appli 13 `pyproject.toml`, etc. supposent `uv`). Retirer l'onglet, ou en faire une annexe qui se termine par `uv`. C'est aussi l'item `TODO.md` « uv à la place de venv ».
- [ ] **[P0]** `_appli25.qmd:2` étape « optionnelle » alors que 26 à 28 dépendent de `search_hyperparameters`, `--cv`, `rmse_cv`, tag `v0.0.2`, `PARAM_GRID` (`_appli28.qmd:17-25`) : la rendre obligatoire, ou prévoir un checkpoint court.
- [ ] **[P0]** `_appli22a.qmd:6` « créer un dépôt `application-deployment` » vs `_checkpoints.yml` « forker » : choisir le fork (les tags GitOps arrivent avec).
- [ ] **[P0]** `application.qmd:82` promet de « sauvegarder votre avancée dans un tag » mais `overwrite.sh` ne fait que `git stash -u`, `checkout -B main`, `reset --hard` : ajouter un tag de sauvegarde avant le reset, ou corriger le texte.
- [ ] **[P1]** `_appli10.qmd:8-17` utilise `uv` (init, add, build) avant son introduction à l'appli 11 : encadré « admis », ou déplacer l'appli 10 après la 11. Viole la règle de la chaîne.
- [ ] **[P2]** Noms de fichiers et ressources : `code/appli17_*.py` inclus par 18 et 19 (renommer), orphelins `code/appli25_*_part1.py` et `code/appli26_*.py`, ids DOM en double (`application.qmd:579` et `:628`, `pre-appli10`), deux boîtes `appli13` consécutives (`:705` et `:744`), `figures/argo_appli20a.png` et `pipeline_llm_appli27` (anciens numéros), tags distants obsolètes (`appli19a`, `19b`, `20a`, `20b`, `22`), aucun shortcode pour `appli29` ni les tags `*_llm`.

### Cohérence avec la correction (à vérifier contre `src/` et `gitops/`)
- [ ] **[P1]** `_appli13.qmd:34,93` `COPY pyproject.toml` sans `uv.lock` : `COPY pyproject.toml uv.lock ./` + `uv sync --locked`, et en faire un point pédagogique. `:57` taille d'image `978MB` probablement périmée. `:118` « Par besoin de refaire » → « Pour éviter de refaire ».
- [ ] **[P1]** `_appli20.qmd:23` `CMD ["./app/run.sh"]` vs correction `["bash","-c","./app/run.sh"]` ; `:4` « script `app/run.sh` à la racine du projet » ambigu.
- [ ] **[P1]** `_appli10.qmd:33,44` `duckdb>=1.5.6` et `uv_build>=0.12.5` vs `duckdb>=2.0.0` dans la correction ; `pyarrow` listé mais absent du `pyproject.toml` du tag `appli13`.
- [ ] **[P1]** `_appli14.qmd:18` CI `pylint --fail-under=5` alors que l'appli 2 et `TODO.md` (case « pre-commit » cochée) recommandent Ruff / pre-commit : passer à `uv run ruff check`. Numérotation 1, 3, 4, 5. Parle de tests alors que l'appli 9 (tests) est optionnelle.

### Valeurs en dur et placeholders
- [ ] **[P1]** `lgaliana` : `_appli18.qmd:132`, `_appli25.qmd:126`, `_appli27.qmd:97`, `code/appli17_api_main.py:22`, `code/appli25_api_main.py:10`, `_appli29.qmd:169` ; `linogaliana` : `_appli28b.qmd:66`.
- [ ] **[P1]** Quatre conventions de placeholders (`votre_compte_docker_hub` en 20 / 21, `username_dockerhub` en 22b / 25, `<your_github_username>` et `<your_sspcloud_username>` en 22a, `<DOCKERHUB_USERNAME>` en 27 / 28) : seules les formes du script `overwrite.sh` (`<GITHUB_USERNAME>`, `<DOCKERHUB_USERNAME>`, `<SSPCLOUD_USERNAME>`, `<APP_NAME>`) sont détectées. Unifier.

### Pédagogie et découpage
- [ ] **[P1]** Étape 8d trop grosse (DuckDB, `check_*`, bbox Filosofi, nettoyage, `.gitignore`) ; étape 18 aussi (cinq sous-étapes avec solutions complètes) : la scinder en 18a, 18b, 18c.
- [ ] **[P1]** `_appli16b.qmd` : deux sections « Application 16b » (`:3` et `:45`), renommer la seconde 16c.
- [ ] **[P1]** `_appli8b` : l'onglet « Pyarrow et s3fs » n'utilise pas `s3fs` ; `pa.fs` demande `import pyarrow.fs`.
- [ ] **[P1]** Robustesse à l'IA (les consignes sont collables dans un LLM) :
  1. question de compréhension par étape, répondable seulement à partir des sorties de l'élève (« Quel est le SHA de l'image dans le pod ? ») ;
  2. « point de preuve » par checkpoint (`docker images`, URL d'un run Actions, `argocd app get`) ;
  3. variantes par élève (bucket, nom d'appli, grille d'hyperparamètres) ;
  4. explication écrite de l'erreur avant d'ouvrir l'indice ;
  5. revue de PR orale courte sur une étape tirée au sort (dépend de la décision « évaluation »).

### Items `TODO.md` à terminer
- [ ] Script de checkpoint : `overwrite.sh` fait déjà `checkout -B main` + reset. Reste une branche dérivée (`git switch -c work-appliN`) et les `branches:` de `docker.yaml` (`main`, `dev`). `git push` ne pousse que la branche courante ; le vrai risque est `git push --tags` (voir ci-dessous).
- [ ] Lister à chaque checkpoint les modifications à appliquer (bucket S3, compte DockerHub, etc.).
- [ ] Modèle sur S3 : l'appli 27 passe déjà par le registre MLflow, reformuler l'item.
- [ ] Noms `dvf-xxx` : renommer l'`Application` ArgoCD (`ensae-mlops` → `dvf-argocd`, `_appli22a.qmd:14`), et les secrets (`api-jeton` → `dvf-api-jeton`, `mlflow-secrets` → `dvf-mlflow-secrets`).
- [ ] Ruff dans `[tool]` : seul `extend-exclude` est défini (`_appli11_uv.qmd:23`), ajouter `select` et `line-length`.
- [ ] Helm et Vault restent à écrire (voir aussi PR `deployment`).

### Outillage et API
- [ ] **[P2]** `_appli22b.qmd:32-52` actions Docker `@v3`, `@v5`, `@v5` vs `checkout@v7` et `deploy-pages@v5` à l'appli 23 : aligner ; `setup-qemu` inutile.
- [ ] **[P2]** `_appli15.qmd:28` `uvx pre-commit install` inscrit dans le hook un chemin d'environnement temporaire : `uv tool install pre-commit` ou `uv add --dev pre-commit` + `uv run`.
- [ ] **[P2]** `git push --tags` (appli 22b, 25, 27, 28) pousse aussi les tags `appliN` du fork : `git push origin vX`.
- [ ] **[P2]** `_extensions/checkpoint/checkpoint.lua` et `_appli0.qmd:112` : `version=2.1.24` en dur. `init.sh` désinstalle `flake8` mais règle encore `flake8.args`. Bloc `{.python}` de `_appli0.qmd:66` qui est du bash.
- [ ] **[P2]** `_appli21.qmd:71-75` `cors-allow-origin: "*"` avec `allow-credentials: "true"` est rejeté par les navigateurs. `ingress-nginx` serait en fin de support (annoncée pour mars 2026) : **à vérifier**, et signaler si le SSP Cloud migre.
- [ ] **[P2]** `_appli22a.qmd:10` `source-line-numbers="8-9,13"` → `"8-10,13"` (4 annotations).
- [ ] **[P2]** Versions de Python hétérogènes : 3.13 (Docker, `requires-python`), `--python 3.12` (`_appli11_uv.qmd`), `python3.10` (`_appli11_venv.qmd`).
- [ ] **[P2]** Scories : `</details>` orphelin et étapes 1 et 3 redondantes (`uv init` deux fois) dans `_appli11_uv.qmd`, notes `[^pythonversion2]`, `[^pydantic]` (`_appli4`), `[^init]` (`_appli10`) non référencées ; `_appli3.qmd` « ci-dessus 👆️ » sans exemple visible ; `_appli2.qmd:5` `ruff check` présenté comme formatter.
- [ ] **[P2]** Typos : `_appli0.qmd:38` « ce lancer » (→ se lancer), `:47` « Clôner » ; `_appli10.qmd:11` « crée » (→ créé), `:52` « aborescence » ; « embarasser » (`_appli11_*`) ; `_appli21.qmd:93` « l'URL auquel » ; `_appli29.qmd:385` « Enregister ».
- **Traduction EN** : l'ensemble du fil rouge est en français (`application.qmd`, 36 étapes, `_cors.qmd`, snippets) alors que `_quarto-en.yml` y renvoie. Aucun bloc `when-profile`. À traduire en dernier, après stabilisation du FR et des corrections ; en attendant, indiquer « non traduit ».

---

## PR `evaluation`

Fichiers : `chapters/evaluation.qmd` (FR seulement), slides `introduction.qmd:194-199`.

- [ ] **[P0]** Nombre de parcours (voir PR `introduction`) et parcours « Publication » absent.
- [ ] **[P0]** `:106` et `:111` se contredisent (« idéalement un projet d'un cours précédent » vs données qui ne doivent pas venir d'un cours précédent).
- [ ] **[P1]** `:123,125,128` `requirements.txt` / `environment.yml`, « linter et/ou formatter », `cookiecutter` : aligner sur `pyproject.toml` + `uv`, Ruff, et sur ce qu'enseignent les chapitres révisés.
- [ ] **[P1]** Soutenance orale (slides `:197-199`) absente du chapitre ; **politique d'usage de l'IA** à écrire (autorisé, à déclarer, ce que vérifie la soutenance) ; trancher la revue de code (décision n° 1).
- [ ] **Traduction EN** : à faire (chapitre absent de `chapters/en/`).

---

## PR `galerie`

Fichiers : `chapters/galerie.qmd`, `chapters/galerie/projets.yml`, `scripts/galerie.py`, `chapters/gallery.ejs`.

- [ ] **[P0]** `:70` liste 3 parcours alors que `projets.yml` en a un 4e (« Publication ») : aligner (voir PR `introduction`).
- [ ] **[P2]** Relire les liens de la galerie (non vérifiés par l'audit).
- [ ] **Traduction EN** : à faire (la page est générée depuis `projets.yml`, vérifier ce qui doit être traduit).

---

## Récapitulatif des traductions EN à faire

| Chapitre | État EN | À faire |
|---|---|---|
| introduction | traduit | mise à jour après la PR FR |
| code-quality | traduit, incomplet | principe 3 manquant, Zen de Python, exemple progressif |
| projects-architecture | traduit, incomplet | blocs en français, arborescence manquante |
| big-data | traduit, restes de FR | commentaires et `code-summary` |
| portability | traduit, plus court | comparer par diff, après la réécriture `uv` |
| git, yaml101, linux101, evaluation, galerie | absent | traduction complète |
| deployment, mlops | absent | traduction après rédaction / reprise FR |
| application (36 étapes) | absent | traduction complète, en dernier |
| slides | synchronisées FR / EN | garder synchronisées à chaque PR |
