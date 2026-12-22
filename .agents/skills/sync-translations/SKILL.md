---
name: sync-translations
description: Load this skill ONLY when the user explicitly asks to sync, check, update or verify FR/EN translations of the course website (e.g. "sync the translations", "check the EN version is up to date", or invokes /sync-translations). Do NOT load it automatically after editing French content, and do NOT start a translation pass unless the user asked for one.
---

# Sync FR/EN translations (course website)

Run this skill **only on explicit request** from the user (a ask to sync, check or update translations, or `/sync-translations`). Never start a translation pass on your own initiative after editing French content.

When run, keep the English versions of the course website in sync with the French ones, as a **separate pass over the changed files** — not inline during each edit. Goal: translate only what changed, reading as little context as possible.

## Scope and limits

- Only the `website` repository. Never touch `application-correction-admin`, `application`, `application-deployment` or any other repository.
- This skill covers **FR/EN sync only**. The other rules of `AGENTS.md` (instructions ↔ corrections sync, step names, step-chain consistency) still apply and are not handled here.
- Do not commit, do not run `update-tags.sh`, do not create or push tags.

## Inputs

The user may provide a list of changed files or a diff. Otherwise, derive them yourself in the `website` repo:

```bash
git status --porcelain
git diff --name-only          # unstaged
git diff --cached --name-only # staged
```

Keep only files that contain French prose: `chapters/*.qmd` (FR part), `slides/sections/*.qmd`, `slides/index.qmd`. If the EN counterpart was already edited during the same task, just verify consistency instead of re-translating.

## File layout: how FR and EN map

### Chapters

Each chapter lives in `chapters/<name>.qmd`. The French prose sits inside a `::: {.content-visible when-profile="fr"}` block; the English version is either:

- **included from a separate file**: the `when-profile="en"` block contains `{{< include "/chapters/en/<name>.qmd" >}}`, and the EN prose lives in `chapters/en/<name>.qmd` (currently: `big-data`, `code-quality`, `introduction`, `portability`, `projects-architecture`) ;
- **inline**: the EN prose sits directly in the `when-profile="en"` block of the same file (currently: `galerie`).

The YAML frontmatter carries both languages: `title` / `title-en` and `description` / `description-en`. Update the `-en` fields when the FR fields change.

Chapters with **no** `content-visible` block are FR-only for now: `application.qmd`, `chapters/applications/_appliN.qmd`, `deployment.qmd`, `evaluation.qmd`, `git.qmd`, `linux101.qmd`, `mlops.qmd`, `yaml101.qmd`. Do **not** create EN versions of them unless the user asks; flag them as untranslated in the report.

### Slides

- FR: `slides/sections/<name>.qmd`, deck assembled by `slides/index.qmd`.
- EN: `slides/sections/en/<name>.qmd`, deck assembled by `slides/index-en.qmd`.
- The two trees should be perfectly synchronized, otherwise inform the user. Match files by name; flag asymmetries, don't "fix" them silently.

### Slide anchors

Chapters embed slides with `{{< slides some-anchor >}}` and link to them with `#/some-anchor` URLs. The anchor must match a slide **title** in `slides/sections/` (FR) resp. `slides/sections/en/` (EN). If you change a slide title in FR, check that the corresponding EN title and every anchor referencing it (in chapters, both languages) still resolve; update anchors or flag the mismatch.

## Procedure

1. **List the changed FR files** (see Inputs).
2. **For each file, locate the EN counterpart** using the layout above.
3. **Read only what you need**: the changed hunks (`git diff <file>`) plus the corresponding EN section. Do not re-read whole files when a hunk suffices.
4. **Translate the changed FR content into EN**, mirroring the structure: same heading hierarchy, same bullet lists, same callouts. Never translate: code chunks, commands, file paths, figure paths, URLs, footnote identifiers, shortcodes (`{{< checkpoint appliN >}}`, `{{< slides ... >}}`, `{{< include ... >}}`), step names (`appliN`, `appli20a`...).
5. **Update frontmatter** `title-en` / `description-en` if the FR fields changed.
6. **Check the chapter opening box** (see below) if the chapter's content, objectives, prerequisites or referenced application steps changed.
7. **Check slide anchors** (see above) if slide titles changed.
8. **Report** at the end: files updated, what was translated, anything flagged as untranslated or inconsistent, any anchor issue. Let the user validate the rendering (`uv run quarto preview`, FR and EN profiles) unless they asked you to run it.

## Chapter opening box

Every lecture chapter (not the slides) opens with a collapsible callout-tip box: `Dans ce chapitre` / `In this chapter`, with `Objectifs` / `Objectives`, `Prérequis` / `Prerequisites`, `Mise en pratique` / `Hands-on practice`. When a chapter changes, verify the box still matches (objectives added/removed, new prerequisites, a step of the running example renamed or moved) and update it in **both** languages. `linux101.qmd`, `git.qmd` and `yaml101.qmd` have no "Mise en pratique" entry.

## Formatting rules (from AGENTS.md)

- Write each paragraph on a **single line** in the source; do not wrap.
- Leave a **blank line before bullet lists** (`-`, `*`, `+`).
- Prefer `**bold**` over `__bold__`.
- Code chunks are not executed (`eval: false`): code shown in pages is not checked by the build — copy it verbatim from the FR version.

## Glossary

| FR | EN |
|---|---|
| Bonnes pratiques | Best practices |
| Mise en production | Putting into production |
| Dans ce chapitre | In this chapter |
| Objectifs | Objectives |
| Prérequis | Prerequisites |
| Mise en pratique | Hands-on practice |
| Application fil rouge | Running example (navbar: "Application") |
| Qualité du code | Code quality |
| Structure des projets | Projects structure |
| Traitement des données volumineuses | Big data |
| Portabilité | Portability |
| Déploiement | Deployment |
| Galerie des projets passés | Past student projects |
| Modalités d'évaluation | Evaluations |

Use the existing EN files as the reference for tone and terminology: when in doubt, match how similar passages were already translated rather than inventing a new rendering.
