---
name: audit-lisibilite
description: Load this skill ONLY when the user explicitly asks for a readability or UX audit of a course chapter or of the site (e.g. "audite la lisibilité du chapitre big-data", "ce chapitre est dur à lire", or "/audit-lisibilite big-data"). Audit how easy the French chapter is to read and scan - text structure, density, emphasis, callouts, figures, code, and page layout (line width, contrast, animations, table of contents) - and write audit-lisibility/lisibility-<chapter>.md, a short report of prioritized tickbox findings. Read-only on chapters and styles. Do NOT load automatically after an edit. Factual accuracy, best practices, language and code correctness belong to audit-chapter; translations to sync-translations; slides to sync-chapter-slides.
---

# Audit de lisibilité d'un chapitre

Évaluer si un étudiant peut **parcourir** le chapitre, **comprendre** chaque section à la première lecture et **retrouver** une information plus tard. Le livrable est un rapport `audit-lisibility/lisibility-<nom>.md`. L'audit ne modifie ni chapitre, ni slide, ni CSS : l'utilisateur choisit ensuite les points à traiter.

## Entrée et périmètre

- Entrée : un nom de chapitre (`big-data`, `big-data.qmd` ou `chapters/big-data.qmd`). S'il manque ou ne correspond à aucun fichier, le demander. Un chapitre à la fois.
- Contenu français uniquement : bloc `when-profile="fr"` et includes français. Ignorer l'anglais et les slides.
- Hors périmètre : exactitude, actualité, orthographe et validité du code (`audit-chapter`). Un problème flagrant de ce type se signale en une ligne dans la réponse, pas dans le rapport.
- Pour `application.qmd`, les défauts du projet de départ font partie de l'exercice : ne juger que la présentation des consignes.

## Méthode

### 1. Mesurer

```bash
python3 .agents/skills/audit-lisibilite/scripts/mesures.py chapters/<nom>.qmd
```

Le script compte les mots, le gras, les blocs de code, les callouts et les figures par section, puis liste les paragraphes, phrases et légendes longs. Il ne suit pas les includes : pour `application.qmd`, le lancer aussi sur les `_appliN.qmd` concernés.

Les seuils ci-dessous sont des **repères internes pour savoir où regarder**, pas des normes. Un dépassement ne devient un constat que si la lecture confirme une gêne ; un passage sous les seuils peut être difficile à lire.

| Mesure | Regarder de près à partir de |
|---|---|
| Paragraphe ou puce | 100 mots |
| Phrase | 40 mots |
| Légende de figure | 40 mots |
| Section sans sous-titre | 500 mots |
| Gras | 2 passages pour 100 mots, ou plus de 3 dans un paragraphe |

### 2. Lire le chapitre en entier, comme un étudiant

**Structure**

- Les titres, lus seuls dans le sommaire, racontent-ils la progression du chapitre ? Un titre annonce un contenu précis, pas seulement un thème.
- Chaque section dit-elle d'emblée à quoi elle répond ? L'idée principale vient en tête de paragraphe, les détails ensuite.
- Un paragraphe porte-t-il une seule idée ? Repérer les "D'abord... Ensuite... Enfin" enfouis dans un bloc : ce sont souvent des paragraphes ou une liste.
- Une comparaison d'options selon les mêmes critères est-elle en prose alors qu'un tableau serait plus clair ?
- L'encadré "Dans ce chapitre" est-il présent ? S'il manque, le signaler (sa rédaction relève de `sync-opening-boxes`).

**Charge de lecture**

- Le gras désigne-t-il les quelques termes à retenir, ou des phrases entières ? Lire uniquement le gras d'une section : il doit donner son résumé.
- Un terme est-il employé avant d'être expliqué ? Combien de notions nouvelles arrivent dans le même paragraphe ?
- Une même idée est-elle répétée à plusieurs endroits sans apport ?
- Un passage historique ou secondaire retarde-t-il l'essentiel ? Il peut être raccourci ou déplacé dans un callout.
- Les callouts restent-ils des compléments ? Un callout indispensable à la suite devrait être dans le texte ; plusieurs callouts qui se suivent n'attirent plus l'attention.

**Figures, code et résultats**

- La figure est-elle près du passage qui la cite, et dans le bon ordre ? La légende dit ce qu'il faut y voir ; l'explication va dans le texte.
- Un bloc de code long est-il précédé de ce qu'il faut y remarquer ? Le code répété entre étapes laisse-t-il voir la ligne qui change ?
- Des résultats chiffrés à comparer sont-ils dispersés entre plusieurs sorties, sans tableau récapitulatif ?

### 3. Vérifier la mise en page

Lire `css/styles.css`, `css/theme-*.scss` et `_quarto.yml`, puis rendre le chapitre selon les consignes d'`AGENTS.md` (aperçu arrêté d'abord) et inspecter le HTML dans `_site/`.

- **Largeur de ligne** : la calculer à partir de la grille et de la taille du texte ; viser environ 60 à 80 caractères. Présenter le résultat comme une estimation.
- **Contraste** : calculer les ratios WCAG des couleurs réellement utilisées, dans les deux thèmes. Niveau AA : 4,5:1 pour le texte courant, 3:1 pour le grand texte. Les éléments purement décoratifs ne sont pas concernés.
- **Mouvement** : une animation automatique de plus de 5 secondes doit pouvoir être arrêtée (WCAG 2.2.2). `prefers-reduced-motion` ne suffit pas à lui seul.
- **Sommaire** : profondeur suffisante pour se repérer, sans devenir une seconde page.

Il n'y a pas de navigateur ici : ne jamais affirmer avoir vu la page. Ce qui demande un œil est formulé comme une question à l'utilisateur.

## Principes pour les solutions

- Proposer le changement le plus léger qui règle le problème : découper avant de réécrire, déplacer avant de supprimer.
- Ne pas tout transformer en listes. Un raisonnement a besoin de phrases reliées entre elles ; la liste sert aux éléments réellement parallèles.
- Ne pas appauvrir le cours : une notion retirée d'un passage doit être déplacée, déjà présente ailleurs, ou signalée comme une coupe à valider.
- Respecter les règles de style d'`AGENTS.md` (ton impersonnel, callouts dépliés, `---`, identifiants ASCII). Avant de proposer de renommer un titre ou une ancre, vérifier les liens entrants et l'ancre des slides.
- Donner une solution directement applicable : où couper, quel titre, quelles colonnes de tableau.

## Rapport

Si le rapport existe déjà, le lire, revérifier ses points dans l'état actuel et le mettre à jour en place, en gardant les identifiants. Retirer les points résolus ou écartés par l'utilisateur.

1. Une ligne d'en-tête : chapitre, date, révision.
2. Une ligne de mesures clés, pour comparer après correction.
3. `### Majeur` (freine la compréhension ou fait perdre le fil) puis `### Mineur` (confort).
4. Ce qui touche le CSS ou la configuration, donc toutes les pages, va dans `audit-lisibility/lisibility-general.md` (identifiants `GEN-xx`), sans répéter un point déjà ouvert.

Chaque point est une puce indépendante :

    - [ ] **LIS-01** --- `chapters/big-data.qmd:65` : le problème et sa conséquence pour le lecteur. **Solution** : la modification proposée.

Regrouper les occurrences d'un même problème et viser une quinzaine de points au plus : au-delà, ne garder que les plus utiles. Ne pas lister ce qui va bien. Ne pas commiter le rapport.

Dans la réponse, donner le chemin du rapport, les trois à cinq points qui changeraient le plus la lecture, et ce qui n'a pas pu être vérifié.

## Traiter les points

Sur demande séparée uniquement ("traite LIS-01 et LIS-03"). Appliquer, relancer le script et le rendu, puis cocher la case avec une note "Fait : ..." courte. Signaler que les slides et la version anglaise peuvent être à revoir, sans les modifier.
