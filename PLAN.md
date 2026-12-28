# Plan d'amélioration du cours, par chapitre

Objectif : mettre à jour le contenu du cours pour atteindre l'état de l'art actuel en vue de l'année scolaire 2026/2027. Le plan est organisé **par chapitre** : chaque section correspond à une PR de reprise du chapitre (contenu FR et slides FR associées). Légende : **[P0]** faux ou cassé, **[P1]** périmé ou incohérent, **[P2]** finition.

**Règles communes** : la traduction EN est reportée à une passe globale une fois les mises à jour FR terminées (y compris les slides).

---

## PR `infra` — faite (#55, #66)

- Build et CI fiabilisés : workflow de publication corrigé (permissions, rendus FR et EN indépendants, brouillons EN exclus du rendu), favicon déclaré, métadonnées du projet nettoyées.
- Performances : images servies directement depuis `/static/` (poids du site fortement réduit), médias non référencés supprimés, principales images compressées.
- Affichage : shortcode `{{< slides ancre >}}` généralisant l'embed des slides dans les chapitres ; refonte typographique du site (lisibilité, numérotation des sections, thème sombre, notes de bas de page FR/EN qui ne s'écrasent plus).
- Conventions de style formalisées dans `AGENTS.md`.

## PR `introduction` — faite (#51, #57)

- Chapitre : section sur les bonnes pratiques à l'heure de l'IA générative, concept de « mur de la production », annonce des chapitres à venir (LLMOps, codage agentique), liens et typos corrigés.
- Slides FR reworkées : nouvelle slide IA avec encart sur l'usage du codage agentique dans le cours, illustrations ajoutées (Venn des métiers data, figure exploration/production, logo Onyxia Datalab), annonce du futur chapitre « codage agentique ».
- Reste : harmoniser la slide Évaluation avec le chapitre, une fois la décision « évaluation » prise.

## PR `linux101` — faite (#60)

- Corrections de fond : lien Katacoda mort remplacé par GitHub Codespaces, placeholders supprimés au profit de liens réels, script d'exemple réparé, avertissement sur les commandes irréversibles et sur la relecture d'une commande avant de la coller (pertinent avec les assistants IA).
- Environnement aligné sur le cours : références conda supprimées au profit de `uv` / `.venv`, sorties de terminal réelles (Ubuntu 24.04 du SSP Cloud).
- Finitions : blocs de sortie recolorés en bash, alt-texts, nouvelle section « Pour aller plus loin ».

## PR `git` — faite (#63)

- Chapitre repris en profondeur : explication du modèle *snapshot* des commits plus factuelle, `main` remplace `master`, `git switch` remplace `git checkout`, liens et ancres cassés corrigés.
- Sécurité des secrets : `.env` hors Git dès la création du dépôt, conduite à tenir en cas de leak, pièges du `.gitignore` et des notebooks traités.
- Volet collaboratif étoffé : protection de `main` (règles de branche, CODEOWNERS, status checks), stratégies de divergence (fast-forward, merge, rebase) avec résolution de conflits, authentification documentée.
- Slides mises à jour en conséquence.

## PR `yaml101` — faite (#64)

- Contenus faux corrigés (référence Mustache, URLs cassées) et style impersonnel appliqué.
- Manifestes Kubernetes corrigés (`apiVersion`, typage des valeurs) et typage implicite du YAML expliqué (pièges YAML 1.1, ancres et alias, validation avant application).
- Slide « Validation » restructurée autour des deux grandes sources d'erreur (indentation, typage implicite).

## PR `code-quality` — faite (#65)

- Chapitre repris autour de Ruff comme outil principal (Pylint et Black relégués à l'historique), avec des sorties de terminal réellement exécutées.
- Nouveau principe 4 « Tests et contrôles de validité » (chapitre et slides) : `pytest` et vérification de types (`ty`, `mypy`).
- Cellules Python exécutables supprimées du rendu (plus de kernel Jupyter démarré inutilement), sorties capturées en statique ; conclusion de chapitre ajoutée.
- Chaîne pédagogique clarifiée avec `projects-architecture` (principe des tests au ch. 4, structure du projet au ch. 5).
- Reste : répercussion EN à la retraduction globale ; alignement `unittest` → `pytest` du fil rouge, suivi dans la PR `application`.

## PR `projects-architecture` — faite (#68)

- Contenu complètement revu : du notebook au script, principes de modularité et séparation code / données / configuration / secrets / tests, projet comme package (`uv init` comme modèle minimal, gestions des dépendances internes et externes, publication d'un pacakge sur pypi), documentation (auto-doc, readme, outils de doc)
- Arborescences alignées entre chapitre et slides (message nuancé : notebooks pour l'exploration, scripts et structure type package pour l'industrialisation) ; template cookiecutter-data-science v2 vérifié et montré sans commandes d'initialisation.
- Arbres convertis au filtre `filetree` (explorateurs de fichiers interactifs, y compris dans les slides).
- Section secrets alignée sur le chapitre `git` (variables d'environnement, `.env`, coffre en production) ; chaîne pédagogique des tests restructurée avec `code-quality`.
- Schémas d'introduction remplacés par ceux de la formation Bonnes pratiques Git & R.

## PR `big-data` — faite (#70)

- Contenu enrichi : gouvernance des données et lakehouse, predicate pushdown, choix des clés de partitionnement, comparatif DuckDB/Polars (Polars ajouté partout), conclusion en grands principes (privilégier le single-node avant le distribué).
- Partie pratique entièrement réécrite en une section « Mise en pratique » : benchmark progressif en quatre étapes (CSV vs Parquet, PyArrow/Polars/DuckDB, filtre sur les lignes, partitionnement), code complet et sorties de mesure intégrées dans la page.
- Erreurs corrigées : filtres DuckDB cohérents avec les données utilisées, téléchargement par URL publique complète, partitionnement présenté comme une convention de répertoires et non une propriété native de Parquet.
- Forme alignée sur les conventions du dépôt ; nouveaux skills (audit de chapitre, synchronisation chapitre/slides, arborescences `filetree`).

---

## PR `portability` — à faire (structurante, avant les autres chapitres techniques)

- [ ] **[P0]** Réécrire le chapitre autour de `pyproject.toml` + `uv` : il n'enseigne encore que venv, conda et `pip freeze`, en contradiction avec les slides et le fil rouge.
- [ ] **[P0]** Moderniser la partie Docker : images de base à jour, Dockerfile de production (multi-stage, utilisateur non root, healthcheck), sorties de build réelles.
- [ ] **[P1]** Corriger les incohérences du chapitre et des slides (ports, instruction `USER`, `ADD` vs `COPY`, exemples datés, `pyproject.yaml`, versions d'actions).
- [ ] **[P2]** Finitions : typos, alt-texts.

Les encarts « Dans ce chapitre » et « À retenir » sont déjà en place (PR #66).

## PR `agentic-coding` — à construire (nouveau chapitre « Bonnes pratiques et codage agentique »)

Chapitre annoncé dans les slides d'introduction, à insérer dans la partie « bonnes pratiques de développement », après `git`, `code-quality` et `projects-architecture` dont il réutilise les notions.

- [ ] **[P0]** Rédiger le chapitre FR en partant de la section IA de `introduction.qmd` : fichiers d'instructions (`AGENTS.md`), revue de code généré (relire le diff, petits commits atomiques), tests comme spécification donnée à l'agent, hygiène des secrets avant la première session, limites et rôle d'interface renforcé du data scientist.
- [ ] **[P1]** Créer les slides associées, les inclure dans le deck et la navbar, et ajouter les renvois depuis `introduction.qmd`.
- [ ] **[P1]** Articuler avec la décision « évaluation » (politique d'usage de l'IA) et avec les sujets préparatoires déjà identifiés (commits d'un agent, robustesse à l'IA du fil rouge).
- [ ] Traduction EN reportée (règle commune).

## PR `deployment` — à faire

Le chapitre est une page « en construction » (bloc commenté en partie périmé, à trier sans rien réutiliser sans vérification).

- [ ] **[P0]** Rédiger le chapitre à partir des slides : API (REST), Kubernetes (état déclaratif, Pod / Deployment / Service / Ingress, ConfigMaps et Secrets, sondes), CI/CD (anatomie d'un workflow GitHub Actions), GitOps / ArgoCD, Helm, orchestration / DAG.
- [ ] **[P1]** Mettre à jour les slides (versions d'actions, restes de l'exemple Titanic) et couvrir les sujets absents : secrets et permissions CI, cache, validation des manifestes avant application, analyse d'images.
- [ ] **[P2]** Alt-texts des figures.

## PR `mlops` — à faire

- [ ] **[P0]** Trancher et rédiger les TODO visibles du chapitre ; réparer les chemins d'images cassés.
- [ ] **[P1]** Corriger les contenus périmés : stages MLflow dépréciés (enseigner les alias), URI `runs:/` incomplètes, MLflow et BentoML présentés à tort comme des orchestrateurs.
- [ ] **[P1]** Couvrir les sujets absents : monitoring concret (Evidently, Prometheus, Grafana), options de serving, versionnement des données et des modèles, CI pour modèles, LLMOps, signature et sécurité des modèles (pickle).
- [ ] **[P2]** Finitions : lien cassé dans les slides, typos, alt-texts.

## PR `application` (fil rouge) — à faire

Chaque modification se reporte dans `application-correction-admin` (et inversement) ; jamais de tag créé, déplacé ou poussé sans accord. Probablement à découper en plusieurs PR par groupes d'étapes.

- [ ] **[P0]** Rétablir la cohérence de la chaîne et des checkpoints : tag `appli11a` manquant, étape `venv` sans issue (à retirer ou à convertir en annexe qui se termine par `uv`), étape 25 dite optionnelle alors que les suivantes en dépendent, promesse de sauvegarde non tenue par `overwrite.sh`, fork vs création du dépôt GitOps à trancher.
- [ ] **[P1]** Aligner les instructions sur la correction (`src/` et `gitops/`, à vérifier contre les dépôts frères) : `uv.lock` dans les copies Docker, versions de dépendances, CI sous Ruff plutôt que pylint.
- [ ] **[P1]** Unifier les valeurs en dur et les placeholders (comptes DockerHub / GitHub / SSP Cloud écrits sous plusieurs conventions différentes).
- [ ] **[P1]** Alléger la pédagogie : scinder les étapes trop grosses (8d, 18), renforcer la robustesse à l'IA (questions de compréhension, points de preuve aux checkpoints, variantes par élève).
- [ ] **[P2]** Outillage et finitions : versions d'actions GitHub alignées, `git push --tags` qui pousse aussi les tags de checkpoints, versions de Python hétérogènes, renvoi cassé vers les exercices big-data supprimés, typos, alt-texts.

## PR `parcours` — à faire (avec la décision « évaluation », avant `evaluation` et `galerie`)

- [ ] **[P0]** Redéfinir l'ensemble des parcours (nombre, contenu, objectifs) : 4 dans les slides, 3 dans `evaluation.qmd` et `galerie.qmd`, 4 dans `projets.yml`.
- [ ] **[P1]** Aligner partout une fois la refonte faite (slides FR/EN, `introduction`, `evaluation`, `galerie`, script de galerie) et articuler avec les chapitres révisés (`uv`, Ruff, etc.).

## PR `evaluation` — à faire

- [ ] **[P0]** Lever les contradictions du chapitre (provenance des données du projet).
- [ ] **[P1]** Aligner les attendus techniques sur les chapitres révisés (`pyproject.toml` + `uv`, Ruff).
- [ ] **[P1]** Écrire la politique d'usage de l'IA et trancher la soutenance orale / la revue de code (décision structurante).

## PR `galerie` — à faire

- [ ] **[P2]** Relire les liens de la galerie (non vérifiés par l'audit).
