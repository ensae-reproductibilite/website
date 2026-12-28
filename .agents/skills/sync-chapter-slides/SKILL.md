---
name: sync-chapter-slides
description: Load this skill ONLY when the user explicitly asks to check, compare or sync the content of a course chapter (chapters/*.qmd) with its slide deck (slides/sections/*.qmd) — e.g. "check that the architecture chapter and its slides are in sync", "compare the plan of chapter X with its slides", or invokes /sync-chapter-slides. Do NOT load it automatically after editing a chapter or a slide deck, and do NOT start a comparison unless the user asked for one.
---

# Sync chapter ↔ slides (course website)

Run this skill **only on explicit request** from the user (a ask to check/compare/sync a chapter with its slides, or `/sync-chapter-slides`). Never start a comparison on your own initiative after editing a chapter or a slide deck.

When run, compare the **French** content of one lecture chapter (`chapters/<name>.qmd`) with the **French** content of its slide deck (`slides/sections/<name>.qmd`) and produce a structured report file `plan-sync-chapter-slides-<name>.md` at the repository root. The user validates the report, then iterates point by point with the agent to apply the chosen fixes.

## Scope and limits

- Only the `website` repository. Never touch `application-correction-admin`, `application`, `application-deployment` or any other repository.
- **French content only.** The FR/EN sync is a separate pass handled by the `sync-translations` skill. Do not read, compare or edit `chapters/en/*.qmd` or `slides/sections/en/*.qmd` — except to flag in the report that an EN version exists and will need a translation pass afterwards.
- This skill covers **chapter ↔ slides consistency only**. The other rules of `AGENTS.md` (instructions ↔ corrections sync, step names, step-chain consistency, opening boxes) still apply and are not handled here. If the opening box ("Dans ce chapitre") drifted, flag it in the report; do not fix it (that is the `sync-opening-boxes` skill's job).
- Do not commit, do not run `update-tags.sh`, do not create or push tags.
- The report file `plan-sync-chapter-slides-<name>.md` is a **working document**, not course content. Do not commit it unless the user asks. Consider suggesting it be added to `.gitignore` (pattern: `plan-sync-chapter-slides-*.md`).

## Inputs

The user must provide the **chapter name** (e.g. `architecture`, `code-quality`). If omitted, ask for it. If the user provides a list of chapters, process them one at a time (one report file per chapter).

## File mapping: how chapters and slides correspond

### By file name

A chapter `chapters/<name>.qmd` maps to the slide section `slides/sections/<name>.qmd` when both exist. Current mapping:

| Chapter | Slides section | Notes |
|---|---|---|
| `introduction` | `introduction` | Chapter embeds anchor `title-slide` (the deck's title slide from `slides/index.qmd` frontmatter), not the `# Introduction` heading |
| `git` | `git` | |
| `code-quality` | `code-quality` | |
| `architecture` | `architecture` | |
| `big-data` | `big-data` | |
| `portability` | `portability` | |
| `yaml101` | `yaml101` | |
| `deployment` | `deployment` | |
| `mlops` | `mlops` | |

Chapters **without** slides (flag them, do not invent slides): `agentic-coding`, `application`, `evaluation`, `galerie`, `linux101`.

Slide sections **without** a chapter (flag them, do not invent chapters): `conclusion`, `intro-part2`.

### By anchor

Each chapter embeds its slides with `{{< slides <anchor> >}}` and links to them with `#/<anchor>` URLs. The anchor must match a slide **title** in `slides/sections/` (FR): the `# Heading` of the section file, slugified, **without** the emoji prefix (`:one:`, `:two:`...) and **without** the `{.smaller}` attribute.

Example: `# :three: Architecture des projets {.smaller}` in `slides/sections/architecture.qmd` → anchor `architecture-des-projets`, referenced in `chapters/architecture.qmd` as `{{< slides architecture-des-projets >}}` and `.../slides/#/architecture-des-projets`.

Special case: `title-slide` is the reveal.js title slide generated from the `slides/index.qmd` YAML frontmatter, not a heading in any section file.

## What to compare

Read the **FR prose** of the chapter (inside the `::: {.content-visible when-profile="fr"}` block, or the whole file for FR-only chapters) and the **whole** slide section file. Compare along four dimensions:

### 1. Plan / structure

- Extract the heading hierarchy of the chapter (`#`, `##`, `###` — ignore code chunk comments that start with `#`).
- Extract the slide titles (`#` = section title, `##` = individual slides).
- Compare **thematically**, not literally: slides use emoji prefixes (`:one:`...), `{.smaller}` classes and `[**text**]{.orange}` spans that chapters don't have. A slide `## :two: Industrialisation : séparer les couches` and a chapter `## Séparer le code des données et de l'environnement d'exécution` cover the same theme.
- Flag: topics present in one but absent from the other; topics in a different order; a chapter section split into several slides (or vice versa) without equivalent grouping; a slide deck section that no longer matches any chapter part.

### 2. Examples and illustrations

- Code snippets: present in the chapter but not in the slides (or different versions of the "same" snippet).
- Figures/images: referenced in one but not the other.
- Tools, libraries, commands mentioned in one but not the other.
- Use cases and applications (including references to steps of the running example `appliN`).

### 3. Missing points (both directions)

- **Chapter → slides**: notions explained in the chapter that the slides never mention (the slides are supposed to support the oral presentation of the chapter, not replace it — some asymmetry is expected and fine; flag only significant gaps, e.g. a whole chapter section with no slide counterpart).
- **Slides → chapter**: notions on the slides that the chapter never explains (students reading the chapter alone would miss them).

### 4. Anchors and cross-references

- Does the `{{< slides <anchor> >}}` anchor in the chapter still resolve to a slide title?
- Do the `#/<anchor>` full-screen links in the chapter still resolve?
- Do slide titles referenced elsewhere (other chapters, both languages) still exist?

## Procedure

1. **Identify the files**: `chapters/<name>.qmd` (FR part) and `slides/sections/<name>.qmd`. If either is missing, say so and stop (or flag the asymmetry and report on the existing side only, depending on what the user wants).
2. **Read both files** (FR content only). For the chapter, focus on the `when-profile="fr"` block; skip the EN block and `chapters/en/` includes.
3. **Extract the structures**: chapter headings on one side, slide titles on the other. Build a thematic correspondence table.
4. **Compare along the four dimensions** above. For each divergence, note: what the chapter says, what the slides say, and a recommendation (align chapter, align slides, or intentional asymmetry — slides are a support, not a transcript).
5. **Check anchors** (dimension 4).
6. **Write the report** to `plan-sync-chapter-slides-<name>.md` at the repository root, using the format below.
7. **Summarize orally** the main findings and ask the user to validate the report file.

## Report file format

Write the report in **French** (it is a working document for the course authors). Use this structure:

````markdown
# Synchronisation chapitre ↔ slides : `<name>`

> Rapport généré par le skill `sync-chapter-slides` le <YYYY-MM-DD>.
> **Mode d'emploi** : cochez `[x]` les points à traiter, annotez les décisions en commentaire, puis demandez à l'agent de traiter les points cochés. L'agent met à jour ce fichier au fur et à mesure (il coche les points traités et note ce qui a été fait).

**Fichiers comparés**

- Chapitre : `chapters/<name>.qmd` (contenu FR)
- Slides : `slides/sections/<name>.qmd`
- Ancre : `{{< slides <anchor> >}}` → titre de slide `# <titre>`

**Légende** : `[ ]` en attente de validation · `[x]` validé / traité · `[~]` écarté (asymétrie assumée ou sans objet)

---

## 1. Plan / structure

### 1.1 <titre court du point de divergence>

- **Constat** : <description factuelle de la divergence>
- **Côté chapitre** : <ce que dit le chapitre, avec référence à la section>
- **Côté slides** : <ce que disent les slides, avec référence au titre de slide>
- **Recommandation** : <aligner le chapitre / aligner les slides / asymétrie intentionnelle>
- [ ] À traiter

### 1.2 ...

## 2. Exemples et illustrations

### 2.1 ...

(same per-point format)

## 3. Points manquants

### 3.1 Présents dans le chapitre, absents des slides

- [ ] **<notion>** — <où dans le chapitre> / <pourquoi c'est un gap significatif ou non>

### 3.2 Présents dans les slides, absents du chapitre

- [ ] **<notion>** — <où dans les slides> / <pourquoi c'est un gap significatif ou non>

## 4. Ancres et liens

- [ ] **Ancre `{{< slides ... >}}`** : <résolve / ne résolve pas> → <détail si cassé>
- [ ] **Lien plein écran `#/...`** : <résolve / ne résolve pas> → <détail si cassé>

## 5. Hors scope (pour information)

- <box "Dans ce chapitre" à resynchroniser via `sync-opening-boxes` si besoin>
- <version EN à retraduire via `sync-translations` après les changements FR>
- <autres remarks>
````

Keep each finding **atomic** (one checkbox per actionable point) so the user can validate them independently. Group related findings under the same numbered section when they concern the same theme.

## Iteration workflow

After the report is written:

1. **Validation** — the user reads `plan-sync-chapter-slides-<name>.md`, checks `[x]` the points to address, may annotate or rewrite recommendations, and marks `[~]` the points to dismiss.
2. **Processing** — when the user asks to process the validated points (e.g. "traite les points cochés"), edit the chapter and/or slides accordingly, then update the report file: mark processed points as done (e.g. `[x]` with a note "traité le <date> : <what was done>"), and move dismissed points to a "Points écartés" section or mark them `[~]` with the user's rationale.
3. **Re-run** — the user can ask for a new comparison pass at any time; regenerate the report (or update it in place if the user prefers to keep the history).
4. **Rendering** — after edits, let the user validate the rendering (`uv run quarto preview`) unless they asked you to run it. Remember to stop any running preview server (process named `deno` with `quarto.js preview` in its command line) before `quarto render`.

## Formatting rules (from AGENTS.md, applies when editing chapter/slides)

- Write each paragraph on a **single line** in the source; do not wrap.
- Leave a **blank line before bullet lists** (`-`, `*`, `+`).
- Prefer `**bold**` over `__bold__`; italics as `_mot_`, never `*mot*`.
- Incises as `---` (three ASCII hyphens), never Unicode dashes.
- Straight double quotes `"` in prose, never French guillemets `« »`.
- Terminal commands in code blocks prefixed with `$ `; no `$` for file contents or output.
- Code chunks are not executed (`eval: false`): code shown in pages is not checked by the build — check it against the matching correction in `application-correction-admin` when in doubt.
- When editing slides, preserve the reveal.js conventions: `{.smaller}` on titles, `[**text**]{.orange}` / `[**text**]{.blue2}` spans, emoji prefixes (`:one:`...) for numbered sections, `. . .` for incremental lists.
