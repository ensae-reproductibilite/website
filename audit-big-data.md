# Audit du chapitre `big-data`

- **Chapitre** : `chapters/big-data.qmd` (« Traitement des données volumineuses »)
- **Date de l'audit** : 2026-12-28
- **Révision auditée** : branche `reprise-big-data`, commit `549eb7043b2471e0dc1eec96f227c9f6428befb2` (« supprime application », 2026-12-28 11:37 UTC). L'audit a débuté sur le working tree alors que ces changements étaient non commités (base `c9344cc`) ; l'utilisateur les a commités pendant l'audit — le contenu audité est **byte-identique** au commit `549eb70` (md5 `9a50e5c2f42b7339ffd50947b7732c47` vérifié) : suppression de ~495 lignes dans `chapters/big-data.qmd` (toute la section « Applications » + le bloc EN) et réorganisation de `PLAN.md`.
- **Périmètre** : français uniquement (contenu FR du chapitre, frontmatter `title`/`description`, slides FR `slides/sections/big-data.qmd`, includes et snippets FR utilisés). Les versions EN (`chapters/en/big-data.qmd`, `slides/sections/en/`) sont exclues de l'audit de fond ; seul le **mécanisme** de rendu FR/EN du fichier audité est examiné (constat BD-01).
- **Fichiers examinés** : `chapters/big-data.qmd` (106 lignes, intégral), `slides/sections/big-data.qmd` (152 lignes, intégral), `slides/index.qmd` (ordre des includes), `_quarto.yml` / `_quarto-fr.yml` / `_quarto-en.yml` (câblage des profils), `_extensions/slides/slides.lua`, `chapters/references.bib`, `chapters/applications/_appli8.qmd` et `_appli24.qmd` (fil rouge, vérification du renvoi final), `chapters/git.qmd` (témoin de rendu et liens entrants), `.github/workflows/publish.yaml`, `PLAN.md` (réaudit), `static/big-data/` (existence et doublons d'images). Rendus HTML inspectés : `_site/chapters/big-data.html` (FR), `_site/en/chapters/big-data.html` (EN), `_site/slides/index.html`.

---

## Résumé exécutif

| Sévérité | Nombre | Identifiants |
|---|---|---|
| **Bloquant** | 3 | BD-01, BD-02, BD-03 |
| **Majeur** | 8 | BD-04, BD-05, BD-06, BD-07, BD-08, BD-09, BD-10, BD-24 |
| **Mineur** | 14 | BD-11 à BD-23, BD-25 |

**Avancement du traitement** : 0 / 25 constats traités (toutes les cases sont à `- [ ]`).

**Les trois points bloquants** :
1. **BD-01** — le commit `549eb70` a supprimé le bloc EN du chapitre et laissé le div FR non refermé : le rendu du profil EN produit une **page de chapitre vide** (vérifié empiriquement), alors que `publish.yaml` rend les deux profils.
2. **BD-02** — la définition du stockage objet est **fausse** (« divise les fichiers en morceaux appelés objets »).
3. **BD-03** — la légende de la figure DuckDB qualifie DuckDB de « format de base de données en mémoire », en **contradiction avec le message larger-than-memory du chapitre lui-même**.

Le réaudit des constats précédents (PLAN.md du 2026-12-19) donne : 3 points **obsolètes** (#56, #57, #58 — leur code a été supprimé), 1 **résolu** (#5 transverse), 2 **partiellement résolus** (#62, #143 transverse), 4 **confirmés** (#59, #60, #9.6, #8 transverse), 1 **obsolète** (#61). Détail en section « Réaudit ».

---

## Constats

**Légende** : `- [ ]` à traiter · `- [x]` traité (note « Fait : … » ajoutée à la suite de la puce) · les arbitrages utilisateur sont notés dans le texte (case laissée décochée). Les cases sont de vraies cases Markdown, cliquables dans l'aperçu.

### Bloquant

- [ ] **BD-01** — `chapters/big-data.qmd:22` ; bloc EN supprimé par `549eb70` (présent dans `c9344cc`:593-599) : Le div `:::: {.content-visible when-profile="fr"}` (`:22`) n'est jamais refermé ; le bloc `when-profile="en"` + `{{< include "/chapters/en/big-data.qmd" >}}` présent dans le commit parent `c9344cc` a été supprimé. Preuves : warning au rendu FR et EN (`Div at line 14 column 1 unclosed at line 209 column 1, closing implicitly`, absent sur `git.qmd` qui a le même pattern `<details>`) ; rendu `--profile en` → `_site/en/chapters/big-data.html` **sans aucun contenu de chapitre** (0 occurrence des titres de sections) ; `publish.yaml:30-31` rend les deux profils. **Impact** : Page EN du chapitre vide sur le site publié ; source malformée. **Solution** : Restaurer la fermeture du div et le bloc EN (état HEAD), ou basculer explicitement vers un rendu séparé des fichiers EN en modifiant `_quarto.yml`/`_quarto-en.yml`. Ne pas publier l'état actuel.
- [ ] **BD-02** — `chapters/big-data.qmd:72` : « le stockage objet **divise quant à lui les fichiers de données en morceaux appelés "objets"** » — faux : en stockage objet, chaque fichier est un **objet entier** (données + métadonnées + identifiant unique) dans un espace de noms plat ; le découpage en blocs est le principe du *block storage* (sources : AWS, voir bibliographie). **Impact** : Définition fausse d'un concept central de la section « cloud ». **Solution** : Réécrire : « le stockage objet stocke chaque fichier comme un objet autonome — données, métadonnées, identifiant unique — dans un espace de noms plat, sans hiérarchie de répertoires ».
- [ ] **BD-03** — `chapters/big-data.qmd:104` (légende `fig-duckdb-multisrc`) : « DuckDB étant **un format de base de données en mémoire** » — double erreur : DuckDB est un SGBD embarqué, pas un « format » ; et « en mémoire » contredit `:102` qui vante les traitements dont le volume « dépasse la mémoire RAM » (DuckDB déborde sur disque, *out-of-core* documenté). **Impact** : Contradiction pédagogique interne sur l'outil phare du chapitre. **Solution** : « DuckDB étant un SGBD analytique embarqué capable de traiter des données plus grandes que la RAM (débordement sur disque)… ».

### Majeur

- [ ] **BD-04** — `chapters/big-data.qmd:76` : « les objets stockés **ne sont pas limités en taille** » — faux : S3 limite la taille des objets (5 To historiquement, **50 To depuis décembre 2025**). **Impact** : Affirmation fausse sur un service cité comme référence. **Solution** : « les objets peuvent atteindre des tailles considérables (jusqu'à 50 To sur S3) ».
- [ ] **BD-05** — `chapters/big-data.qmd:102` : La *lazy evaluation* et le « plan d'exécution pré-calculé » sont attribués indifféremment à `Arrow` et `DuckDB` — or Arrow est un **format** mémoire colonnaire, pas un moteur : l'optimisation de requêtes est le fait des moteurs (DuckDB, DataFusion, Polars…). **Impact** : Confusion format / moteur au cœur de la section « Frameworks ». **Solution** : Distinguer : Arrow = format d'échange en mémoire ; la *lazy evaluation* et l'optimisation sont des propriétés des moteurs qui l'exploitent (DuckDB, et côté Arrow l'écosystème DataFusion/Polars ; l'API `pyarrow.dataset` offre un pushdown partiel).
- [ ] **BD-06** — `chapters/big-data.qmd:90` : « **capacité native** à produire des fichiers partitionnés » / « possibilité **native** de partitionner… **à la manière d'un index** dans une base SQL » — le partitionnement est une **convention de répertoires** (type Hive) **externe à la spécification Parquet**, mise en œuvre par les frameworks (Spark, `PARTITION_BY` de DuckDB, `pyarrow`) ; l'analogie d'index est trompeuse. **Impact** : Imprécision répétée (« native » ×2) sur un concept enseigné avec figure. **Solution** : Parler de « convention de partitionnement (type Hive) exploitée par les moteurs » et remplacer l'analogie d'index par l'**élagage de partitions** (*partition pruning*).
- [ ] **BD-07** — `chapters/applications/_appli8.qmd:193-197` : Le callout-tip « Exercices supplémentaires sur le format `Parquet` » renvoie vers « les exercices supplémentaires **à la fin du chapitre sur les données** » — section supprimée par le commit `549eb70`. Coquille associée : `))` double parenthèse (`:196`). **Impact** : Parcours fil rouge avec renvoi sans cible. **Solution** : Mettre à jour le callout (supprimer le renvoi ou pointer vers une section existante) ou restaurer des exercices en fin de chapitre ; corriger `))`.
- [ ] **BD-08** — `chapters/big-data.qmd` (fin de chapitre) vs `slides/sections/big-data.qmd` (slide « Résumé ») : La règle de décision « `DuckDB` suffisant la plupart du temps, `Spark` si volumétrie massive » figure dans les slides mais **nulle part dans le chapitre**. **Impact** : Les étudiants qui ne lisent que le chapitre n'ont pas le critère de choix. **Solution** : Ajouter un paragraphe de conclusion au chapitre avec cette règle (ou aligner la slide).
- [ ] **BD-09** — `slides/sections/big-data.qmd:107` (slide « Le format `Parquet` : propriétés ») vs `chapters/big-data.qmd` : « Gestion native des **méta-données** » annoncée dans les slides, jamais expliquée dans le chapitre, alors que le fil rouge l'exploite (`_appli8.qmd:139` : statistiques min/max par bloc permettant le saut de blocs). **Impact** : Notion annoncée sans explication. **Solution** : Ajouter 2-3 phrases dans la section « Formats de données » (footer Parquet, statistiques par groupe de lignes, *predicate pushdown*).
- [ ] **BD-10** — `slides/sections/big-data.qmd:103-104` : « jusqu'à **87 %** moins d'espace qu'un CSV » / « jusqu'à **34x** plus rapide qu'un CSV » **sans source**. Source identifiée lors de cet audit : blog Databricks « What is Parquet? » (benchmark 1 To CSV → 130 Go, 236 s → 6,78 s). **Impact** : Chiffres précis non sourçables par les étudiants ; benchmark vendor sur un jeu particulier. **Solution** : Citer la source **avec son contexte** (benchmark Databricks, jeu de 1 To) ou retirer les chiffres précis.
- [ ] **BD-24** — `chapters/big-data.qmd`, section « Infrastructures » : Les **formats de tables ouverts** (Apache Iceberg, Delta Lake, Hudi) et la notion de **lakehouse** sont absents alors que le chapitre traite longuement des data lakes sur stockage objet — c'est le standard de référence actuel pour fiabiliser un data lake (transactions ACID, évolution de schéma). **Impact** : Omission essentielle sur le sujet « infrastructures de données modernes ». **Solution** : Ajouter au minimum un paragraphe de mention dans la section data lake / cloud (justifier le choix si écarté).

### Mineur

- [ ] **BD-11** — `chapters/big-data.qmd:70-78` vs `slides/sections/big-data.qmd` : La comparaison détaillée filesystem/bloc/objet + S3/MinIO (figures `types-storage.png`, `minio-s3.png`) n'a qu'une puce dans la slide « Infrastructures *cloud* ». **Impact** : Asymétrie significative (détail en section sync). **Solution** : Ajouter une slide de comparaison ou assumer l'asymétrie (voir `plan-sync-chapter-slides-big-data.md` §1.3).
- [ ] **BD-12** — `chapters/big-data.qmd`, 49 occurrences (ex. `:24` `*big data*`, `:46` `*ETL*`, `:64` `*cloud*`) : Italique en `*mot*` au lieu de `_mot_` (règle AGENTS.md). **Impact** : Non-conformité au style du dépôt. **Solution** : Conversion systématique `*…*` → `_…*` (hors `**gras**`).
- [ ] **BD-13** — `chapters/big-data.qmd`, 28 occurrences (`:54`, `:60`, `:68`, `:72`, `:76`, `:78`, `:82`, `:86`, `:90`, `:102`) : Incises en tiret Unicode `—` au lieu de `---` (règle AGENTS.md). **Impact** : Non-conformité au style du dépôt. **Solution** : Remplacer `—` par `---`.
- [ ] **BD-14** — `chapters/big-data.qmd:32`, `:82` (×4) : Apostrophes courbes `’` (5 occurrences) incohérentes avec `'` partout ailleurs. **Impact** : Incohérence typographique. **Solution** : Harmoniser en `'`.
- [ ] **BD-15** — `chapters/big-data.qmd` (détail ligne par ligne en section « Langue et style ») : 14 coquilles ou maladresses relevées (accords, mots manquants, expressions incorrectes). **Impact** : Clarté. **Solution** : Corrections ponctuelles listées ci-dessous.
- [ ] **BD-16** — `chapters/big-data.qmd:68` : Liens `/chapters/portability.html` et `/chapters/deployment.html` en `.html` alors que la convention du dépôt est `.qmd` (et que `:106` utilise `.qmd`). **Impact** : Incohérence de convention. **Solution** : Passer en `/chapters/portability.qmd` et `/chapters/deployment.qmd`.
- [ ] **BD-17** — `chapters/big-data.qmd:76` et `:78` : `@fig-types-storage` cité 3 fois, dont une (`:76`, phrase sur l'API S3) où `@fig-minio-s3` serait la cible pertinent ; `#fig-minio-s3` (`:78`) n'est **jamais appelée** dans le prose. **Impact** : Renvoi vers la mauvaise figure + figure orpheline. **Solution** : Remplacer la citation de `:76` par `@fig-minio-s3`.
- [ ] **BD-18** — `slides/sections/big-data.qmd:19, 24, 28, 37` : 4 typos sur 5 toujours présentes : « Evolutions » (`:19`), « A l'origine » (`:24`), « 80's » (`:28`), « Nécessiter de fixer » (`:37`). Le « … » parasite a disparu. **Impact** : Clarté des slides. **Solution** : « Évolutions », « À l'origine », « années 1980 », « Nécessité de fixer ».
- [ ] **BD-19** — `slides/sections/big-data.qmd:67, 75, 85, 94, 114, 137, 141` : 7 figures en `![]()` **sans texte alternatif**. **Impact** : Accessibilité (lecteurs d'écran). **Solution** : Ajouter un alt descriptif (`fig-alt` pour éviter une légende visible dans reveal.js).
- [ ] **BD-20** — `slides/sections/big-data.qmd:29` « la ***data warehouse*** », `:54` « Une ***data lake*** » vs `chapters/big-data.qmd:46`/`:50` « les *data warehouses* », `:52`/`:54` « un *data lake* » : Genre grammatical incohérent entre slides (féminin) et chapitre (masculin). **Impact** : Cohérence terminologique. **Solution** : Harmoniser (masculin, usage du chapitre).
- [ ] **BD-21** — `static/big-data/` : `bigdatafrontier.webp` et `tigani-big-data-frontier.webp` **strictement identiques** (md5 `a5bc84db…`) : doublon, le chapitre utilise le premier, les slides le second. Autres divergences de figures pour le même concept : `datawharehouse.png` (chapitre, coquille dans le nom) vs `data-warehouse.png` (slides) ; `duckdb-multisrc.png` vs `duckdb-intero.png`. **Impact** : Duplication et incohérence d'illustrations. **Solution** : Supprimer le doublon, harmoniser les figures chapitre/slides (voir sync §2.1).
- [ ] **BD-22** — `chapters/big-data.qmd:54` : `[@ghemawat2003google]` = article « The Google File System » (SOSP 2003), **hors sujet** pour le paradigme MapReduce (papier de référence : Dean & Ghemawat, OSDI 2004 ; `dean2008mapreduce` = version CACM 2008, correcte). **Impact** : Citation erronée. **Solution** : Retirer `ghemawat2003google` de cette citation (ou la déplacer vers la mention HDFS).
- [ ] **BD-23** — `chapters/big-data.qmd:60` : L'article « Big Data is Dead » est publié par **MotherDuck, société cofondée par J. Tigani** — le chapitre ne signale pas ce conflit d'intérêts potentiel. **Impact** : Esprit critique. **Solution** : Une phrase de recul critique (recommandation, pas une erreur).
- [ ] **BD-25** — `chapters/big-data.qmd`, section « Frameworks de traitement » : **Polars** absent (alternative *lazy* naturelle à pandas, basée sur Arrow). **Impact** : Omission à justifier sans viser l'exhaustivité. **Solution** : Mention brève ou arbitrage explicite.

## Exactitude et actualité

Les constats BD-02 à BD-06 et BD-22 concernent l'exactitude factuelle ; ils ont été vérifiés sur sources primaires (bibliographie en fin de rapport, toutes consultées le 2026-12-28) :

- **Stockage objet (BD-02, BD-04)** : les sources AWS décrivent le stockage objet comme des fichiers entiers enrichis de métadonnées dans un espace de noms plat, et documentent une limite de taille d'objet S3 (5 To, portée à 50 To en décembre 2025). Les deux affirmations du chapitre (`:72`, `:76`) sont donc fausses en l'état.
- **DuckDB (BD-03)** : la documentation DuckDB documente explicitement le traitement *larger-than-memory* avec débordement sur disque ; qualifier DuckDB de « format de base de données en mémoire » (`:104`) est doublement inexact et contredit `:102`.
- **Arrow (BD-05)** : la documentation Arrow présente Arrow comme un *format* colonnaire en mémoire inter-langages ; l'exécution et l'optimisation de requêtes relèvent des moteurs. La phrase de `:102` attribue à tort un « plan d'exécution pré-calculé » à Arrow lui-même.
- **Partitionnement Parquet (BD-06)** : la spécification Parquet ne définit pas de partitionnement ; c'est une convention de répertoires (type Hive) exploitée par les moteurs. Le « natif » de `:90` et l'analogie d'index SQL sont à corriger.
- **Article Tigani (BD-23)** : l'article existe bien (MotherDuck, 2023) et la citation `Tigani_2023` est correcte ; seule la mise en perspective (conflit d'intérêts MotherDuck) manque.
- **Chiffres 87 % / 34x (BD-10)** : source identifiée (Databricks) — voir ci-dessus.
- **Points historiques** (bases de données années 1950, relationnel années 1980, déclin Hadoop fin 2010, Google MapReduce) : non revérifiés un par un sur le web, considérés comme établis ; la citation GFS pour MapReduce (BD-22) est en revanche une erreur avérée (l'entrée `ghemawat2003google` de `references.bib` est bien l'article GFS).

Faits vérifiés et **corrects** dans le chapitre : la définition des 3 V [@sagiroglu2013big], le récit data warehouse → data lake → Hadoop, la co-localisation stockage/calcul de Hadoop et l'argument de découplage de Tigani, le caractère orienté colonne de Parquet et son adéquation aux charges OLAP, le partitionnement comme optimisation de lectures filtrées (dans son principe).

## Contenus essentiels manquants

- **BD-08** : règle de décision « distribué vs larger-than-memory » (présente dans les slides, absente du chapitre).
- **BD-09** : métadonnées/statistiques Parquet (annoncées dans les slides, exploitées dans le fil rouge, absentes du chapitre).
- **BD-24** : formats de tables ouverts / lakehouse (Iceberg, Delta Lake) — standard actuel pour fiabiliser les data lakes que le chapitre décrit longuement.
- **BD-25** : Polars — à arbitrer (le cours ne vise pas l'exhaustivité).
- Remarque pédagogique (non chiffrée) : le chapitre ne contient **plus aucun bloc de code ni exercice** dans le chapitre (0 occurrence de ` ``` `) ; si ce choix est assumé (renvoi vers le fil rouge en `:106`), il faut traiter le renvoi cassé de `_appli8.qmd` (BD-07) pour que la chaîne reste cohérente.

## Langue et style

**Style (règles AGENTS.md)** : BD-12 (italique `*…*`, 49 occurrences), BD-13 (tirets `—`, 28 occurrences), BD-14 (apostrophes courbes, 5 occurrences), BD-16 (liens `.html`). Conformes en revanche : paragraphes sur une seule ligne, ligne vide avant les listes à puces, gras en `**…**`, guillemets droits dans la prose, pas de callout replié (le chapitre n'a plus de callout).

**Coquilles et maladresses (BD-15)** — corrections concrètes :

| Ligne | Actuel | Correction |
|---|---|---|
| `:24` | « bases pour l'entraînement de modèles de ML de plus en plus gourmands » | reformuler : « des bases de données pour l'entraînement de modèles de ML… » |
| `:26` | « l'évolutivité des chaines de production » | « chaînes de production » |
| `:34` | « données non-structurées » | harmoniser avec `:50` « non structurés » (sans trait d'union) |
| `:44` | « ## Evolution des infrastructures de données » | « Évolution » |
| `:46` | « c'est à dire des systèmes » | « c'est-à-dire » |
| `:56` | « Le trait commun entre ces outils **et** qu'ils sont très scalables » | « **est** qu'ils sont… » |
| `:56` | « le JSON… **tient la dragée haute** » | expression incorrecte → « tient le haut du pavé » |
| `:56` | « `ElasticSearch` » | « Elasticsearch » (graphie officielle) |
| `:76` | « **vie** des jetons d'accès » | « **via** des jetons d'accès » |
| `:78` | « l'API S3, qui **est devenu** le standard dominant » | « devenue » (accord avec API) |
| `:82` | « pré visualisables » | « prévisualisables » |
| `:82` | « les différentes librairies de lecture de fichiers **intègre** nativement leur lecture » | « **intègrent** » + supprimer la redondance « lecture… lecture » |
| `:86` | « supérieures **à celle** d'un fichier `CSV` » | « à **celles** » |
| `:86` | « les **formats colonnes** populaires » | « formats **colonnaires** » |

Slides (BD-18) : « Evolutions » → « Évolutions » (`:19`), « A l'origine » → « À l'origine » (`:24`), « 80's » → « années 1980 » (`:28`), « Nécessiter de fixer » → « Nécessité de fixer » (`:37`).

Note : conformément à la décision consignée dans PLAN.md (#7), les anglicismes (« efficient », « scalable ») et l'orthographe rectifiée ne sont pas signalés.

## Exemples de code

Le chapitre audité (commit `549eb70`) ne contient **aucun bloc de code** : toute l'ancienne section « Applications » (benchmarks CSV/Parquet, décorateur `measure_performance`, requêtes DuckDB/Arrow) a été supprimée par ce commit. En conséquence :

- les constats historiques #56 (requêtes `DEPT IN ('11','31','34')` incohérentes), #57 (décorateur cassé) et #58 (`memory_profiler`, `os.system("mc cp …")`, URL `curl` incomplète) sont **obsolètes** : le code n'existe plus (0 occurrence de `DEPT IN`, de `memory_profiler` ou de blocs ` ``` ` dans le chapitre ; `memory_profiler` est absent de tout le FR du dépôt) ;
- le paragraphe final (`:106`) renvoie vers le fil rouge pour la pratique : **vérifié** — `_appli8.qmd` (lecture Parquet sur S3 avec DuckDB, saut de blocs par statistiques) et `_appli24.qmd` (partitionnement DVF lu par DuckDB-WASM) illustrent bien *lazy evaluation* et partitionnement avec DuckDB ;
- en contrepartie, le renvoi de `_appli8.qmd:196` vers les « exercices supplémentaires à la fin du chapitre » est **cassé** (BD-07) ;
- aucun code à exécuter ou à comparer à `application-correction-admin` dans le chapitre lui-même ; les dépôts frères n'ont pas été modifiés.

## Renvois, figures et tableaux

- **Références croisées** : toutes les `@fig-*` citées (9) et `@sec-new-formats` résolvent vers des ids existants et uniques — vérifié dans le HTML rendu FR (`_site/chapters/big-data.html` : 9 `href="#fig-…"` avec cible, 2 `href="#sec-new-formats"` avec cible). Aucun tableau (`tbl-`) dans le chapitre.
- **Anomalie** : BD-17 (`@fig-types-storage` cité à la place de `@fig-minio-s3` en `:76` ; `#fig-minio-s3` orpheline).
- **Images** : les 11 figures + l'image de frontmatter existent toutes dans `static/` (vérifié fichier par fichier). Doublon et divergences chapitre/slides : BD-21.
- **Liens** : BD-16 (`.html` vs `.qmd` en `:68`) ; les 5 liens entrants vers le chapitre depuis d'autres chapitres sont valides ; l'ancre de slides et le lien plein écran résolvent (vérifiés sur rendu frais des slides) ; l'URL de production en dur dans le `<summary>` (`:14`) est un point transverse connu (PLAN #8).
- **Shortcode** : `{{< slides traitement-des-donn%C3%A9es-volumineuses >}}` génère bien l'iframe `../slides/#/traitement-des-données-volumineuses` dans le HTML FR.

## Synchronisation avec les slides

L'appel obligatoire au skill `sync-chapter-slides` a été effectué ; le rapport détaillé est dans **`plan-sync-chapter-slides-big-data.md`** (à la racine du dépôt). Synthèse :

- **Plan** : ordre thématique aligné (Infrastructures → Formats → Frameworks) ; numérotation `:four:` cohérente avec le deck.
- **Écarts chapitre → slides** : comparaison détaillée des stockages + S3/MinIO survolée dans les slides (BD-11) ; paragraphe NoSQL absent des slides (asymétrie mineure).
- **Écarts slides → chapitre** : règle de décision DuckDB/Spark (BD-08), métadonnées Parquet (BD-09), « écrit une fois, lu fréquemment », limite des frameworks in-memory traditionnels (slide dédiée, une phrase dans le chapitre).
- **Figures** : trois concepts illustrés par des fichiers différents des deux côtés, dont un doublon strict (BD-21) ; plusieurs figures présentes d'un seul côté (liste dans le rapport de sync §2.2).
- **Ancres** : toutes résolvent (ancre `traitement-des-données-volumineuses` vérifiée dans le rendu frais de `slides/index.qmd`) ; aucun autre chapitre ne référence d'ancre de slides `big-data`.
- **Genre grammatical** : slides au féminin (« la data warehouse », « Une data lake ») vs chapitre au masculin (BD-20).

## Vérifications et rendu

Commandes exécutées (aucun serveur `quarto preview` actif au préalable — seuls des processus `lsp.js` de l'extension VS Code, non tués) :

| Commande | Résultat |
|---|---|
| `uv run quarto render chapters/big-data.qmd` (profil FR) | **Succès**, 1 warning : `Div at line 14 column 1 unclosed at line 209 column 1, closing implicitly` (cause : fence `::::` de `:22` jamais refermée — BD-01 ; le repérage « ligne 14/209 » est interne à Quarto, le fichier ne fait que 106 lignes) |
| `uv run quarto render chapters/big-data.qmd --profile en` | Succès technique mais **page EN vide** : `_site/en/chapters/big-data.html` ne contient aucun titre de section du chapitre (preuve de BD-01) |
| `uv run quarto render slides/index.qmd` | Succès ; ancre `id="traitement-des-données-volumineuses"` présente dans `_site/slides/index.html` |
| `uv run quarto render chapters/git.qmd` et `index.qmd` (témoins) | Sans warning — confirme que le warning est spécifique à `big-data.qmd` |

Contrôles dans le HTML généré (FR) : prose FR présente ; iframe slides avec la bonne ancre ; 9 références de figures et 2 références de section résolues ; 11 figures avec ids uniques. **Aucune validation visuelle** (pas de navigateur headless dans cet environnement) : la vérification est structurelle uniquement.

## Réaudit des constats précédents

**Documents consultés** : `PLAN.md` (audit du 2026-12-19, section « PR `big-data` » : items #56 à #62 et #9.6 ; items transverses #5, #8, #143 mentionnant explicitement ce chapitre). **Aucun fichier `audit-big-data.md` préexistant** : c'est le premier rapport d'audit formel de ce chapitre, le PLAN.md faisant office d'audit précédent. L'état audité (commit `549eb70` : suppression de la section « Applications » et du bloc EN) a été pris en compte dans chaque réaudit.

| Ancien point | Vérifications effectuées (cet audit) | Statut | Preuve / emplacement actuel |
|---|---|---|---|
| **#56** [P0] requêtes DuckDB `DEPT IN ('11','31','34')` incohérentes avec `RPindividus_24.parquet` | grep `DEPT IN` dans le chapitre ; lecture du diff de suppression | **Obsolète** | 0 occurrence : tout le code concerné a été supprimé avec la section « Applications ». Effet de bord créé : BD-07 (renvoi cassé depuis `_appli8.qmd`) |
| **#57** [P0] décorateur de benchmark cassé (`math` non importé, indentation, double exécution) | grep de blocs de code dans le chapitre | **Obsolète** | 0 bloc ` ``` ` dans le chapitre audité : code supprimé |
| **#58** [P1] `memory_profiler` non maintenu, `os.system("mc cp")`, URL `curl` incomplète | grep `memory_profiler` / `mc cp` dans tout le FR du dépôt | **Obsolète** | Code supprimé ; `memory_profiler` absent de tous les chapitres et applications FR |
| **#59** [P1] absents : Polars, `to_pandas()`/dtypes, formats de tables/lakehouse, DuckDB qui déborde sur disque | re-lecture intégrale du chapitre actuel + vérification web (DuckDB out-of-core, Arrow) | **Confirmé** (reformulé) | BD-24 (formats de tables/lakehouse), BD-25 (Polars), BD-03 (DuckDB *larger-than-memory* mal présenté). Sous-point `to_pandas()`/dtypes : **obsolète** (code supprimé) |
| **#60** [P1] slides `:103-104` « 87 % / 34x » sans source | re-lecture des slides + recherche web de la source | **Confirmé** | Toujours sans source en `slides/sections/big-data.qmd:103-104` ; source identifiée : blog Databricks « What is Parquet? » → recommandation actualisée en BD-10 (citer avec contexte ou retirer) |
| **#61** [P2] titres « Partie 1/2/3 », « Application 3 {.smaller} » orphelin, etc. | grep `Partie`/`Application` dans chapitre et slides ; lecture intégrale des slides | **Obsolète** | Aucun de ces titres n'existe plus (structure refondue en `:one:/:two:/:three:` dans les slides, section Applications supprimée dans le chapitre) |
| **#62** [P2] typos slides FR (5 occurrences) | grep des 5 chaînes dans les slides actuelles | **Partiellement résolu** | 4 sur 5 toujours présentes (`:19`, `:24`, `:28`, `:37`) → BD-18 ; le « … » parasite a disparu |
| **#9.6** [P2] alt-texts (chapitre « 1 figure », slides « 7 ») | inventaire des figures des deux côtés | **Confirmé** pour les slides, **résolu** pour le chapitre | Slides : 7 figures `![]()` sans alt (`:67, 75, 85, 94, 114, 137, 141`) → BD-19. Chapitre : les 11 figures ont toutes une légende descriptive (l'« 1 figure » de l'audit initial était une erreur de comptage) |
| **#5** (transverse) [P2] `giebler2019leveraging` citée nulle part : la citer dans `big-data.qmd` ou la retirer | grep dans `references.bib` et dans le chapitre | **Résolu** | L'entrée a été **retirée** de `references.bib` ; toutes les clés citées dans le chapitre existent dans le `.bib` |
| **#143** (transverse) [P1] identifiant `sec-new-formats` dupliqué FR/EN (include résolu avant filtrage par profil) | comparaison FR/EN des ids ; analyse du câblage des profils ; rendus FR et EN | **Partiellement résolu** | Dans l'état audité, la duplication a disparu **parce que le bloc EN a été supprimé** (au prix de BD-01). Si le bloc EN est restauré tel quel, la duplication reviendra : `chapters/en/big-data.qmd:67` définit aussi `{#sec-new-formats}`. Cause structurelle à traiter lors de la retraduction EN (préfixer les ids par langue) |
| **#8** (transverse) [P2] lien « cliquer ici » avec URL de production en dur | lecture du `<summary>` (`:14`) | **Confirmé** | Toujours en dur ; point transverse non spécifique à ce chapitre, l'ancre elle-même est valide |

## Points vérifiés sans anomalie

- Les 12 images référencées (11 figures + frontmatter) existent dans `static/`.
- Toutes les clés bibliographiques citées (`sagiroglu2013big`, `chaudhuri1997overview`, `ghemawat2003google`, `dean2008mapreduce`, `Tigani_2023`, `mesnier2003object`, `samundiswary2017object`, `li2020big`, `abdelaziz2023optimizing`, `dondon2023quels`) existent dans `chapters/references.bib`.
- Toutes les références `@fig-*` / `@sec-*` résolvent vers des cibles existantes et uniques (HTML rendu FR).
- Ancre de slides et lien plein écran : résolvent (rendu frais des slides) ; iframe générée correctement.
- Numérotation `:four:` de la section slides cohérente avec l'ordre du deck.
- Liens entrants vers le chapitre depuis `application.qmd:345`, `architecture.qmd:221`, `git.qmd:463`, `introduction.qmd:173`, `yaml101.qmd:64` : cibles valides.
- Paragraphe final (`:106`) sur le fil rouge : exact (`_appli8.qmd` et `_appli24.qmd` couvrent bien DuckDB, lecture colonnaire et partitionnement).
- Style : paragraphes mono-ligne et ligne vide avant les listes respectés ; gras en `**…**` ; guillemets droits.
- Rendu FR : succès, sans erreur (hors warning BD-01).

## Limites et points restant à vérifier

- **Pas de validation visuelle** : environnement sans navigateur headless ; contrôles structurels du HTML uniquement. La validation visuelle reste à faire par l'utilisateur (`uv run quarto preview`).
- **Contenu EN non audité** (hors périmètre) : `chapters/en/big-data.qmd` a été modifié le jour de l'audit et contient encore les anciennes sections « Applications » ; son état n'a pas été examiné. Le mécanisme FR/EN du fichier FR, si, a été audité (BD-01).
- **Dépôts frères** : lus partiellement (`_appli8.qmd`, `_appli24.qmd` survolés pour vérifier le renvoi final et BD-07) ; pas de vérification systématique contre `application-correction-admin` (le chapitre n'a plus d'exercices propres dans l'état audité). Toute modification de `_appli8.qmd` devra être répercutée dans les corrections, avec accord préalable.
- **Affirmations historiques** (dates, déclin Hadoop) non revérifiées une par une sur le web.
- **« 10 fois moins de place en Parquet qu'en CSV »** (`:84`) : affirmation non sourcée, non vérifiée expérimentalement lors de cet audit (formulation prudente « il n'est pas rare de voir »).
- Le warning de rendu cite des numéros de ligne internes à Quarto (« ligne 14 / 209 ») qui ne correspondent pas au fichier source (106 lignes) ; la cause identifiée (fence `::::` de `:22` non refermée) est étayée par le témoin `git.qmd` sans warning, mais la correspondance exacte des numéros n'a pas été élucidée.
- Le devenir pédagogique de la suppression de la section « Applications » (chapitre désormais 100 % prose) est un **choix à confirmer par l'utilisateur** ; l'audit signale ses effets de bord (BD-07) sans le remettre en cause en soi.

## Bibliographie (sources web consultées le 2026-12-28)

1. AWS — *What is Object Storage?* — https://aws.amazon.com/what-is/object-storage/ (définition : objets = fichiers entiers + métadonnées + identifiant, espace de noms plat) — pour BD-02.
2. AWS — *Block vs File vs Object Storage* — https://aws.amazon.com/compare/the-difference-between-block-file-object-storage/ (contraste découpage en blocs vs objets) — pour BD-02.
3. AWS — *Amazon S3 FAQs* — https://aws.amazon.com/s3/faqs/ (limites de taille d'objet) — pour BD-04.
4. AWS What's New, décembre 2025 — *Amazon S3 increases the maximum object size to 50 TB* — https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-maximum-object-size-50-tb/ (limite portée de 5 To à 50 To) — pour BD-04.
5. DuckDB — *Out of Memory Errors* (documentation aktuelle) — https://duckdb.org/docs/current/guides/troubleshooting/oom_errors (moteur *out-of-core*, débordement sur disque, *larger-than-memory*) — pour BD-03.
6. Apache Arrow — *Overview* — https://arrow.apache.org/overview/ (Arrow = format colonnaire en mémoire inter-langages, pas un moteur de requêtes) — pour BD-05.
7. Apache Parquet — *Overview* — https://parquet.apache.org/docs/overview/ (la spécification du format ne définit pas le partitionnement ; convention de répertoires type Hive externe au format) — pour BD-06.
8. MotherDuck — Jordan Tigani, *Big Data is Dead* (2023) — https://motherduck.com/blog/big-data-is-dead/ (existence de l'article, thèse « the big data frontier keeps receding », auteur CEO/cofondateur de MotherDuck) — pour BD-23 et la vérification de `Tigani_2023`.
9. Databricks — *What is Parquet?* — https://www.databricks.com/blog/what-is-parquet (benchmark à l'origine des chiffres « 87 % moins d'espace / 34x plus rapide » : 1 To CSV → 130 Go Parquet, 236 s → 6,78 s) — pour BD-10.

---

*Audit en lecture seule : aucun chapitre, slide, snippet ou fichier de correction n'a été modifié. Seuls les deux rapports (`audit-big-data.md`, `plan-sync-chapter-slides-big-data.md`) ont été créés. Aucun commit, push ou tag.*
