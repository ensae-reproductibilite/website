# Audit de `chapters/architecture.qmd`

- **Date** : 2026-12-27
- **Branche** : `reprise-chapitre-architecture`
- **Périmètre** : `chapters/architecture.qmd` (915 lignes) + cohérence avec `code-quality.qmd`, `introduction.qmd`, le fil rouge (`chapters/applications/`), les slides et la configuration du site.
- **Méthode** : lecture intégrale ; **exécution réelle des exemples de code** (uv 0.14.0, Python 3.14.7) ; vérification des renvois croisés `@sec-*` / `@fig-*`, des ancres et des assets ; rendu Quarto (profils `fr` et `en`) ; confrontation avec le comportement réel d'`uv` (`uv init`, `uv add`, `uv build`, `uv sync`, `uv lock`).
- **Suivi** : `- [ ]` = point ouvert, `- [x]` = traité. Les numéros de ligne renvoient à la version auditée (ligne 906 modifiée sans décalage ; passe « typos et grammaire » du 2026-12-27 : ligne vide ajoutée avant l'ex-l. 789, soit un décalage +1 au-delà).

> **Note** : le point **F1** (lien cassé l. 906) a été corrigé après l'audit, le 2026-12-27 (lien vers `/chapters/agentic-coding.qmd`).

---

## 1. Points validés (vérifications passées)

- **Exemples de code exécutés, sorties exactes** : `uv run python main.py` → `9575.0` ; `uv run python src/nom_du_projet/preprocess.py` → liste des communes nettoyées identique au caractère près (repr Python, guillemets compris) ; `python src/preprocess.py` → `ModuleNotFoundError: No module named 'src'` puis `ImportError: attempted relative import with no known parent package` (import relatif) — tous reproduits à l'identique.
- **Sortie `pytest` authentique** : Python 3.14.7 (version locale), `pytest-9.2.0` et `pluggy-1.7.0` = dernières versions publiées à la date de l'audit.
- **Renvois croisés** : toutes les références `@sec-*` / `@fig-*` résolvent (rendu sans warning) ; ancres externes OK (`code-quality.qmd#les-tests-avec-pytest`, `portability.qmd#virtualenv`) ; ancre slides `architecture-des-projets` présente dans le deck rendu.
- **Assets** : toutes les images présentes ; fallback Excalidraw → PNG correct ; bloc `.notebook-comparison` rendu en 2 colonnes avec les classes custom (`column-jupyter`, `column-git`) ; extension `filetree` fonctionnelle.
- **Arborescence `uv init` (l. 383-390)** = sortie réelle d'`uv init` 0.14 (pas de `main.py` racine, `src/mon_projet/__init__.py`) ; normalisation `mon-projet` → `src/mon_projet/` vérifiée.
- **`pandas` dépend bien de `numpy` + `python-dateutil`** (encore vrai en pandas 3.1.2, version courante à la date de l'audit).
- **Renvois « chapitre précédent » exacts** : `ruff check`, `ruff format`, section `[tool.ruff]` et annonce du `pyproject.toml` sont bien dans `code-quality.qmd` ; la reprise de l'exemple `calcul_moyenne` est cohérente avec le callout de `code-quality.qmd` qui renvoie vers `architecture.qmd#organiser-les-tests` (ancre existante et utilisée).
- **Test `test_calcul_moyenne_liste_vide`** : `ZeroDivisionError` bien levée par `0 / 0`.

---

## 2. Fond — corrections prioritaires

- [x] **F1 — Lien cassé (l. 906)** : `[codage agentique](/chapters/agentique.qmd)` pointait vers un fichier inexistant (warning Quarto `Unable to resolve link target`). **Corrigé le 2026-12-27** : lien vers `/chapters/agentic-coding.qmd` (chapitre initialisé avec frontmatter + bandeau WIP).
- [x] **F2 — Section « Faire de son projet un _package_ » (l. 744-757) : prémisse obsolète avec uv 0.14.** **Traité le 2026-12-27** selon le cadrage utilisateur, faits revérifiés empiriquement (uv 0.14.0, projet jetable) : (1) la section présente désormais `[build-system]` comme **généré par `uv init`** --- le projet est un _package_ `Python` **natif** dès l'initialisation --- et non comme une étape à ajouter ; (2) le _backend_ `uv_build` est présenté comme **natif à `uv`**, la génération d'artefact est donc **quasi gratuite** (`uv build` → wheel + sdist dans `dist/`, testé) ; (3) seule la **publication** est présentée comme l'étape supplémentaire (redistribution aux utilisateurs finaux via `pip install`, `PyPI` ou index interne) ; (4) cascades traitées : `uv sync` (ex-l. 713) --- conditionnel « si le `pyproject.toml` déclare `[build-system]` » supprimé, installation du projet en mode _editable_ explicitée ; ex-l. 584 et callout ex-l. 618 --- « `uv` charge automatiquement `src/` dans `sys.path` » remplacé par le mécanisme réel (installation _editable_ rendue possible par le `[build-system]`) ; point d'entrée --- note ajoutée ex-l. 392 (`uv init` génère déjà `[project.scripts]` + une fonction `main` dans `src/nom_du_projet/__init__.py` ; le `main.py` racine est une convention du cours, explicitée) et rappel dans la section package (`uv run nom-du-projet`, testé : affiche « Hello from nom-du-projet! »). Le callout-tip « Ai-je vraiment besoin de _build_ mon projet ? » est conservé (cohérent avec le nouveau cadrage). Le bloc `[build-system]` montre la ligne réellement générée (`requires = ["uv_build>=0.14.0,<0.15.0"]`, instantané de version comme pour F9). Rendu Quarto vérifié (aucun warning, ancres OK).
  - l. 713 (`uv sync`) : le conditionnel « *si* le `pyproject.toml` déclare `[build-system]` » est trompeur puisque c'est le cas par défaut ;
  - l. 584 et 618 : « `uv` charge automatiquement `src/` dans `sys.path` » décrit mal le mécanisme réel (installation *editable* du projet, rendue possible par ce build-system) ;
  - non-dit pédagogique : `uv init` crée déjà un point d'entrée (`uv run mon-projet`, testé) — le `main.py` racine ajouté par le cours est une convention à expliciter.
- [x] **F3 — Callout « pas de dossier `data/` » (l. 420-428) en tension avec le reste du cours.** **Fermé le 2026-12-27** (consigne utilisateur : ne pas nuancer, le but est bien l'absence de `data/` local) : callout conservé tel quel ; exemples du chapitre alignés sur ce principe — `config.yaml` (l. 246-247) en `s3://mon-bucket/mon-projet/raw/dvf.parquet` (entrée) et `s3://mon-bucket/mon-projet/processed/resultats.parquet` (sortie), `main.py` de @sec-principes-modularite (l. 166) en `s3://mon-bucket/mon-projet/raw/dvf.csv` (préfixes cohérents avec le callout). **Point (c) du fil rouge** (`data/` local gitignoré des `_appliN`, repos `../application` et `chapters/applications/`) : hors périmètre de cet audit, **à traiter lors de la passe application** — rappelé ici pour ne pas le perdre.
- [x] **F4 — Callout « `uv` vs `requirements.txt` » (l. 700-702) : deux affirmations datées.** **Traité le 2026-12-27** : callout entièrement reformulé (formulation proposée puis validée telle quelle par l'utilisateur). Distinction écrit à la main vs généré (`pip freeze` / [`pip-compile`](https://pip-tools.readthedocs.io/) de `pip-tools`) pour la question directes/transitives ; concession sur l'amélioration du résolveur de `pip` depuis 2020, limites réelles conservées (lenteur sur gros environnements, pas de lockfile, pas de hashes par défaut, régénération manuelle) ; sur-vente d'`uv` (« conflits extrêmement rares ») et généralisations non sourcées retirées au profit d'avantages vérifiables (lockfile complet avec hashes, résolution `Rust` plus rapide, venvs unifiés) ; exemple actualisé `pandas==3.1.2` (cohérence F9). Option non retenue : mention explicite du backtracking de `pip` 20.3.
- [x] **F5 — l. 176** : « substitue à cette convention les imports **absolus** par le nom du package » et « se trouve dans `sys.path` quand le script est lancé **depuis celle-ci** ». **Traité le 2026-12-27** : (1) « les imports absolus » supprimé, remplacé par « remplace le préfixe `src.` de ces imports par le nom du package » (les deux formes étant des imports absolus, la distinction réelle est le préfixe) ; (2) « se trouve dans `sys.path` quand le script est lancé depuis celle-ci » → « `Python` place dans `sys.path` le dossier du script, indépendamment du répertoire depuis lequel on le lance --- ici la racine du projet, qui contient `src/` », aligné sur le mécanisme expliqué en @sec-appels-internes (`sys.path[0]` = dossier du script, indépendant du cwd). Observation signalée à l'utilisateur sans modification : l'ouverture de @sec-appels-internes (l. 491, « Exécuté depuis la racine du projet... ») garde une implication cwd, conservée car l'audit jugeait cette section correcte.
- [x] **F6 — l. 756** : « concept au cœur du **chapitre suivant** (/chapters/portability.qmd) » — deux « chapitres suivants » différents (big-data l. 221, portability l. 756). **Traité le 2026-12-27** selon la consigne utilisateur (« citer le chapitre en question à chaque fois ») : l. 221 → « Le chapitre [Traitement des données volumineuses](/chapters/big-data.qmd) » (apposition redondante retirée, le titre du chapitre étant identique) ; l. 756 → « le chapitre [Portabilité](/chapters/portability.qmd) ». Le pluriel générique « chapitres suivants du cours » (l. 126) est conservé, ne visant aucun chapitre précis.
- [x] **F7 — l. 422** : « des chemins `HTTP`… (URI de la forme `s3://`) » — une URI `s3://` n'est pas un chemin HTTP. **Traité le 2026-12-27** : reformulé en « des URI `s3://` déclarées dans les **fichiers de configuration / secrets** (par exemple `s3://mon-bucket/chemin/vers/fichier.parquet`) ». La mention « API de requêtage de fichiers en `HTTP` » du callout S3 (l. 226) est correcte (l'API s'interroge bien en HTTP) et conservée.
- [x] **F8 — l. 897** : « `Sphinx` ou `MkDocs` pour de la documentation spécifique `Python` ». **Traité le 2026-12-27** par arbitrage utilisateur : MkDocs retiré ; la phrase recommande désormais `Sphinx` pour la documentation spécifique `Python` et `Quarto` seul comme outil agnostique au langage (« ou encore » → « ou », « plus agnostique » → « agnostique »). MkDocs n'apparaissait nulle part ailleurs dans le repo (ni version EN, ni autres chapitres, ni slides).
- [x] **F9 — Fraîcheur des exemples (mineur)** : **Traité le 2026-12-27**, vérifié empiriquement (uv 0.14.0, Python 3.14.7, projet jetable) : bornes actualisées dans le bloc `pyproject.toml` et les deux phrases de prose (`pandas>=3.1.2`, `scikit-learn>=1.10.0`, sortie réelle d'`uv add`) ; extrait `uv.lock` actualisé (`requires-python >=3.14`, pandas 3.1.2, numpy 2.5.5, python-dateutil 4.0.0 — qui dépend désormais de `tzdata` et plus de `six`) ; le bloc est désormais explicitement présenté comme un **extrait simplifié** (listes de _wheels_ avec hashs, dépendances conditionnelles et autres packages omis). Laissés intentionnellement : `pandas==2.0` dans le callout `requirements.txt` (relève de F4) et l'ajout optionnel de `requires-python` dans le bloc `pyproject.toml` (proposé à l'utilisateur).

---

## 3. Cohérence / structure

> **Traité le 2026-12-27** : **C1** chapeau inséré sous le H1 à la place des 3 lignes vides (il annonce les 4 H2 et fait le lien avec le principe 3 « standards communautaires » de l'intro, ce qui lève le décalage de titre ; H1 conservé) ; **C2** traité (« quatre fonctions complémentaires », 4ᵉ item « encadrer les contributions » ajouté) ; **C3** traité (`figure10.png` ajouté à la 1ʳᵉ arborescence pour synchroniser les deux arbres, « ci-dessous » → « ci-dessus » ; `README.md` et `.gitignore` restent des ajouts délibérés de la 2ᵉ arborescence, expliqués par le callout qui suit) ; **C4** traité côté `code-quality.qmd` (« configuration de `pytest` » → « intégration de `pytest` dans le projet », tirets de la phrase passés en `---`) ; **C5** traité (4 citations `@fig-` ajoutées, voir la ligne C5) ; **C6** callout « Résister à la tentation de déléguer la rédaction du `README.md` » supprimé et remplacé par un callout conjoint README + doc placé dans « Outils de documentation » (première documentation par les agents à peu de frais en partant du code, mais relecture et touche personnelle surtout dans le README) ; le paragraphe IA du callout maintenance a été retiré, le message étant repris par le callout conjoint qui porte le lien vers le chapitre codage agentique.

- [x] **C1 — l. 374** : le H1 « Adopter une structure de _package_ » est suivi directement d'un H2, sans paragraphe de transition (3 lignes vides). Et son titre ne reflète pas le principe 3 annoncé en intro (« S'appuyer sur les standards communautaires… ») — aligner l'un ou l'autre.
- [x] **C2 — l. 858** : « **trois** fonctions complémentaires » puis **4** sous-sections H3 (la 4ᵉ, « Des modalités de contribution » l. 885, n'est pas annoncée). Dire « quatre » ou intégrer la contribution ailleurs.
- [x] **C3 — Auto-documentation** : `figure10.png` apparaît dans la 2ᵉ arborescence (l. 819) sans exister dans la 1ʳᵉ ; « L'architecture du projet présentée **ci-dessous** » (l. 791) alors que l'arborescence désordonnée est au-dessus → « ci-dessus ».
- [x] **C4 — Synchronisation `code-quality.qmd` → architecture** : le callout « En pratique, des tests dans des fichiers à part » de `code-quality.qmd` annonce que la « **configuration de `pytest`** » est détaillée dans ce chapitre — elle n'y est pas (nommage et imports, oui). À aligner d'un côté ou de l'autre.
- [x] **C5 — Figures jamais citées** : `#fig-dvf-communication` et `#fig-architecture-cible` étaient définies mais jamais référencées. **Traité le 2026-12-27** : 4 citations `@fig-` ajoutées aux endroits pertinents — `fig-dvf-communication` dans le paragraphe « Il excelle aussi pour communiquer » et dans la phrase sur le fil rouge `dvf.ipynb` ; `fig-architecture-cible` dans « Les sections suivantes déclinent… » et dans le callout « pas de dossier `data/` ».
- [x] **C6 — Callouts l. 890 vs l. 902** : « résister à déléguer le README à un LLM » vs « l'IA générative est un très bon cas d'usage » pour la maintenance de la doc — la distinction rédaction initiale / maintenance est faite, mais la juxtaposition peut surprendre ; une phrase de transition explicite aiderait.

---

## 4. Typos et grammaire

> **Traité le 2026-12-27** : les 21 corrections du tableau sont appliquées dans `chapters/architecture.qmd` (rendu Quarto vérifié, sans warning ; coquilles résiduelles : 0). Remarques du tableau également appliquées : « forge logicielle » (l. 41 et 693), « **outil** » plutôt que « librairie » pour `uv` (l. 380 et 629, avec l'accord « est devenu »), harmonisation sur `mon_script.py` (l. 126). Corrections supplémentaires repérées au passage : « fuitent » → « fuient » (l. 42) et espaces en fin de ligne supprimés (l. 553 et 892, en plus de la l. 449).

| Ligne | Actuel | Correction |
|---|---|---|
| 33 | « que l'on a pas forcément développé soi-même » | « que l'on **n'**a pas forcément **développée** » (négation + accord avec *base*) |
| 41 | « instracture » ; « une forge `Git` » | « infrastructure » ; Git n'est pas une forge (aussi l. 693) → « forge logicielle » |
| 42 | « limitent les risques » | « **limite** » (sujet : *maintenir une séparation*) |
| 60 | « de haut en base » | « de haut en **bas** » |
| 66 | « à intervalle régulier » ; « bloquantes. : » | « à intervalles réguliers » ; supprimer le point avant « : » |
| 68, 70 | « **1. Reproductibilité limitée.** : » | « **1. Reproductibilité limitée** : » (point dans le gras + « : » = double emploi ; l'item 3 l. 126 n'a pas ce défaut → harmoniser) |
| 68 vs 126 | `mon_script.py` vs `monscript.py` | harmoniser |
| 130 | « la chaîne.. » | double point |
| 221 | « présente **ces les** infrastructures » ; « éco-système » | « présente ces infrastructures » ; « écosystème » |
| 219 | « noeuds » | « nœuds » |
| 380 | « libairie » | « librairie » (et `uv` est un *outil*, pas une librairie — aussi l. 629 « La librairie `uv` ») |
| 424 | « moins de standard clair » ; « donnée brute, donnée intermédiaire et donnée finale » | « moins de **standards clairs** » ; accords au pluriel |
| 493 | « un bloc d'instruction conditionné » ; comma splice « …`src/get_data.py`, on importe donc… » | « d'instructions conditionné » ; « ; » ou « : » |
| 746 / 756 | « c'est à dire » / « A ce stade » | « c'est-**à-dire** » / « **À** ce stade » |
| 793 | « en entrée de chaine » | « chaîne » |
| 825 | « `Github` ou `Gitlab` » | « `GitHub` » / « `GitLab` » |
| 887 | « que ça soit » | « que **ce** soit » |
| 892 | « consignes précides » ; double espace « personnelle  afin » | « précises » ; espace simple |
| 449 | espace en fin de ligne (« le suivant : ») | supprimer |
| 883 | dernier item de liste terminé par « ; » | « . » |
| 789 | ligne `_Source :…_` collée au `:::` sans ligne vide | ajouter une ligne vide |

---

## 5. Style (règles du repo)

> **Traité le 2026-12-27** (arbitrages utilisateur ; règles actées dans `AGENTS.md`) : italique normalisé sur `_mot_` ; tirets sur `---` (erratum utilisateur : c'est `---` qui produit le tiret quadratin `—` au rendu) ; guillemets droits `"` (avec `\"` échappé dans le `fig-alt` l. 62) ; `$ ` ajouté aux 7 lignes de commande des blocs terminal qui n'en avaient pas (l. 212, 349, 636, 710, 720, 730-731), aucun `$` hors terminal ; backticks sur les noms de langages/outils/plateformes (`Python`, `JSON`, `HTML`, `Jupyter`, `GitHub`, `GitLab`, `Kubernetes`, `AWS`, `SSP Cloud`) et sur les 63 entrées de filetree. Acronymes génériques (`API`, `URI`, `URL`) laissés en texte simple. **Rootdir onyxia conservé** (l. 354) : attendu, le cours recommande le SSP Cloud. Reste ouvert : la reformulation du frontmatter `description`. À noter pour le rendu : la punctuation smart de Pandoc transforme `---` en `—` et `"` en `“”` dans le HTML (les `« »` disparaissent donc du site rendu, remplacés par “ ”). Les autres chapitres n'ont pas été normalisés (passe repo-wide à demander si souhaité).

- [x] **Italique** : mélange `*mot*` (l. 123 `*commit*`, 228 `*protocole*`/`*fournisseur*`, 629/702 `*de facto*`, 887 `*bug report*`/`*features*`) et `_mot_` (partout ailleurs, ex. l. 68 `_faiblesse_`) — la règle du repo préfère `_mot_`.
- [x] **Tirets** : 14 occurrences de « -- » vs 20 de « — » — harmoniser.
- [x] **Guillemets droits** : « "ordonnanceur" » (l. 132), « "chef d'orchestre" » (l. 392, 443, 569) alors que « » est utilisé ailleurs.
- [x] **Blocs terminal** : prompt `$` présent sur certains (l. 510, 543, 601, 607), absent sur d'autres (l. 349, 638, 712, 722, 731) — harmoniser.
- [x] « En Python » sans backticks (l. 283) alors que la règle demande `Python` en backticks.
- [x] **Backticks incohérents dans les filetrees** (certains fichiers en backticks, d'autres non, ex. l. 779-786 vs 396-416).
- [x] **l. 354** : `rootdir: /home/onyxia/work/mon-projet` — **conservé tel quel** (décision utilisateur : le cours recommande le SSP Cloud, ces chemins sont attendus ; règle actée dans `AGENTS.md`, y compris pour `code-quality.qmd`).
- [x] **Frontmatter `description`** : reformulé le 2026-12-27 en « Principes d'architecture permettant de produire des projets modulaires, évolutifs et maintenables. » (formulation utilisateur). `description-en` à resynchroniser lors de la passe de traduction.

---

## 6. Remarques connexes (autres fichiers)

- `code-quality.qmd` : même `rootdir` personnel dans ses sorties `pytest` ; son callout tests annonce une « configuration de `pytest` » non couverte ici (voir C4).
- `chapters/agentic-coding.qmd` : le warning de listing « contains no metadata » est **résolu** depuis l'initialisation du fichier (frontmatter + bandeau WIP, commit `6c4a8a9`).
- `chapters/en/architecture.qmd` : ne contient pas de lien vers le chapitre agentic-coding — pas de dérive EN sur ce point (à revérifier lors de la passe de traduction).
